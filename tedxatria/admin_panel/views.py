from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from seatselect.models import Seat
from ticketbook.models import Ticket



def admin_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("admin_panel:admin_dashboard")  # If logged in, go to dashboard

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:  # Ensure only staff/admins can log in
            login(request, user)
            return redirect("admin_panel:admin_dashboard")
        else:
            messages.error(request, "Invalid credentials or not an admin.")
            return redirect("admin_login")

    return render(request, "admin_panel/login.html")

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect("admin_login")  # Prevent non-admins from accessing

    seats = Seat.objects.all()
    tickets = Ticket.objects.all()
    return render(request, "admin_panel/dashboard.html", {"seats": seats, "tickets": tickets})

@login_required
def create_seat(request):
    if request.method == "POST":
        seat_number = request.POST.get("seat_number")
        if Seat.objects.filter(seat_number=seat_number).exists():
            messages.error(request, "Seat already exists.")
        else:
            Seat.objects.create(seat_number=seat_number)
            messages.success(request, "Seat created successfully!")
    return redirect("admin_panel:admin_dashboard")

@login_required
def delete_seat(request, seat_id):
    if not request.user.is_staff:
        return redirect("admin_login")

    Seat.objects.filter(id=seat_id).delete()
    messages.success(request, "Seat deleted successfully!")
    return redirect("admin_panel:admin_dashboard")

@login_required
def cancel_ticket(request, ticket_id):
    if not request.user.is_staff:
        return redirect("admin_login")

    ticket = Ticket.objects.get(id=ticket_id)
    Seat.objects.filter(seat_number=ticket.seat_number).update(is_booked=False)  # Make seat available again
    ticket.delete()
    messages.success(request, "Ticket canceled successfully!")
    return redirect("admin_panel:admin_dashboard")

def admin_logout(request):
    logout(request)
    return render(request, "admin_panel/login.html")
