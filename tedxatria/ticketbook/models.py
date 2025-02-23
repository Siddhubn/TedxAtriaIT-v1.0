from django.db import models
import qrcode
from io import BytesIO
from django.core.files.base import ContentFile

class Ticket(models.Model):
    EVENT_CHOICES = [
        ('TedxAtriaIT', 'TedxAtriaIT'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(default=False)
    event = models.CharField(max_length=50, choices=EVENT_CHOICES, default='TedxAtriaIT')
    seat_number = models.CharField(max_length=10, unique=True)
    qr_code = models.ImageField(upload_to='qrcodes/', blank=True)
    is_paid = models.BooleanField(default=False)  # New field to track payment status
    amount = models.DecimalField(max_digits=6, decimal_places=2, default=499.00)  # Fixed ticket price

    def save(self, *args, **kwargs):
        if not self.qr_code:
            qr = qrcode.make(f"Ticket for {self.event} - Seat: {self.seat_number} - Name: {self.name}")
            buffer = BytesIO()
            qr.save(buffer, format="PNG")
            self.qr_code.save(f"qr_{self.name}_{self.seat_number}.png", ContentFile(buffer.getvalue()), save=False)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - {self.seat_number} ({'Paid' if self.is_paid else 'Pending Payment'})"
