from django.urls import path
from .views import admin_login, admin_dashboard, create_seat, delete_seat, cancel_ticket, admin_logout

app_name = "admin_panel"  # ✅ Define namespace here

urlpatterns = [
    path("login/", admin_login, name="admin_login"),
    path("dashboard/", admin_dashboard, name="admin_dashboard"),
    path("create_seat/", create_seat, name="create_seat"),
    path("delete-seat/<int:seat_id>/", delete_seat, name="delete_seat"),
    path("cancel-ticket/<int:ticket_id>/", cancel_ticket, name="cancel_ticket"),
    path("logout/", admin_logout, name="admin_logout"),
]
