"""Event model."""
from django.db import models
from django.utils import timezone

from apps.organizers.models import OrganizerProfile


class Event(models.Model):
    """Represents an event created and managed by an Organization."""

    organizer = models.ForeignKey(
        OrganizerProfile,
        on_delete=models.CASCADE,
        related_name="events",
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    city = models.CharField(max_length=100)
    venue_name = models.CharField(max_length=200)
    event_date = models.DateTimeField()
    ticket_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    total_tickets = models.PositiveIntegerField(default=100)
    available_tickets = models.PositiveIntegerField(default=100)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "events"
        ordering = ["event_date"]

    def __str__(self):
        return f"{self.title} ({self.city})"

