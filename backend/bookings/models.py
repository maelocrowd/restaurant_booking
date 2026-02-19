from django.conf import settings
from django.db import models


class Restaurant(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    address = models.CharField(max_length=255, blank=True)
    phone = models.CharField(max_length=50, blank=True)
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    max_capacity = models.PositiveIntegerField(help_text="Total capacity across all tables")

    def __str__(self) -> str:
        return self.name


class Reservation(models.Model):
    restaurant = models.ForeignKey(Restaurant, related_name="reservations", on_delete=models.CASCADE)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="reservations", on_delete=models.SET_NULL, null=True, blank=True
    )
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=50)

    date = models.DateField()
    time = models.TimeField()
    party_size = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        CONFIRMED = "CONFIRMED", "Confirmed"
        CANCELLED = "CANCELLED", "Cancelled"

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )

    notes = models.TextField(blank=True)

    def __str__(self) -> str:
        return f"{self.name} - {self.date} {self.time} for {self.party_size}"



