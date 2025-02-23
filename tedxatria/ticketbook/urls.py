from django.urls import path
from .views import book_ticket, ticket_details, payment_page

urlpatterns = [
    path('', book_ticket, name='book_ticket'),
    path('ticket/<int:ticket_id>/', ticket_details, name='ticket_details'),
    path('payment/<int:ticket_id>/', payment_page, name='payment_page'),
]
