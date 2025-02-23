from django.db import models

class Seat(models.Model):
    seat_number = models.CharField(max_length=10, unique=True)
    is_booked = models.BooleanField(default=False)  # Tracks seat availability

    def __str__(self):
        return f"Seat {self.seat_number} - {'Booked' if self.is_booked else 'Available'}"

    @staticmethod
    def create_seats():
        """Ensures only 50 seats exist in the database"""
        if Seat.objects.count() == 0:
            for i in range(1, 51):
                Seat.objects.create(seat_number=str(i))
