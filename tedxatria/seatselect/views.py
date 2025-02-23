from django.shortcuts import render
from .models import Seat
from ticketbook.models import Ticket

def seat_selection(request):
    # Ensure 50 seats are created
    Seat.create_seats()

    # Update seat availability from Ticket model
    booked_seats = Ticket.objects.filter(is_paid=True).values_list('seat_number', flat=True)
    Seat.objects.filter(seat_number__in=booked_seats).update(is_booked=True)

    # Fetch only available seats
    available_seats = Seat.objects.filter(is_booked=False)

    return render(request, "seat_selection.html", {"available_seats": available_seats})
