from django.db import models


class Venue(models.Model):
    name = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    rows = models.PositiveIntegerField(default=10)
    cols = models.PositiveIntegerField(default=12)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.city})"


class Event(models.Model):
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE, related_name="events")
    title = models.CharField(max_length=200)
    starts_at = models.DateTimeField()
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Seat(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = "available", "Available"
        LOCKED = "locked", "Locked"
        SOLD = "sold", "Sold"

    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="seats")
    row_label = models.CharField(max_length=10)
    seat_number = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.AVAILABLE)
    version = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ("event", "row_label", "seat_number")
        ordering = ["row_label", "seat_number"]

    def __str__(self):
        return f"{self.event_id} - {self.row_label}{self.seat_number}"
