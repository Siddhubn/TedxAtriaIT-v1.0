from django.db import models
from django.contrib.auth.models import User
from seatselect.models import Seat
from ticketbook.models import Ticket

class AdminProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_admin = models.BooleanField(default=True)  # Ensure only admin users have access

    def __str__(self):
        return self.user.username
