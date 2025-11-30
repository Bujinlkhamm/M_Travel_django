
from django.db import models
from django.conf import settings
from m_travel.destinations.models import Destination # Destination моделийг импортлох

# Booking Model
class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='bookings'
    )
    destination = models.ForeignKey(
        Destination, 
        on_delete=models.CASCADE, 
        related_name='bookings'
    )
    start_date = models.DateField()
    number_of_people = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Хадгалах үед нийт үнийг автоматаар бодох логик
        if not self.total_price:
            self.total_price = self.destination.price * self.number_of_people
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.destination.title}"