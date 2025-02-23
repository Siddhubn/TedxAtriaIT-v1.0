from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Ticket
from seatselect.models import Seat  # Import Seat model for validation

def book_ticket(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        seat_number = request.POST.get("seat_number")

        # Check if the seat exists within the predefined 50 seats
        seat = Seat.objects.filter(seat_number=seat_number, is_booked=False).first()
        if not seat:
            messages.error(request, "Seat number not available or already booked. Please select from available seats.")
            return redirect("book_ticket")

        # Create ticket but mark it as unpaid until payment is completed
        ticket = Ticket.objects.create(name=name, email=email, seat_number=seat_number, is_paid=False)

        return redirect("payment_page", ticket_id=ticket.id)  # Redirect to payment page

    available_seats = Seat.objects.filter(is_booked=False)  # Fetch only unbooked seats
    return render(request, "ticketbook/book_ticket.html", {"available_seats": available_seats})

def payment_page(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == "POST":
        # Mark the ticket as paid
        ticket.is_paid = True
        ticket.save()

        # Update the seat availability in Seat model
        Seat.objects.filter(seat_number=ticket.seat_number).update(is_booked=True)

        # Send email confirmation with ticket details
        send_mail(
            "Your TedxAtriaIT Ticket Confirmation",
            f"Hello {ticket.name},\n\nYour ticket for TedxAtriaIT is confirmed.\nSeat: {ticket.seat_number}\n\nPlease present the attached QR code at entry.",
            settings.DEFAULT_FROM_EMAIL,
            [ticket.email],
            fail_silently=False,
        )

        messages.success(request, "Payment successful! Your ticket is confirmed.")
        return redirect("ticket_details", ticket_id=ticket.id)

    return render(request, "ticketbook/payment_page.html", {"ticket": ticket})

def ticket_details(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    return render(request, "ticketbook/ticket_details.html", {"ticket": ticket})
