"""Organizer profile model."""
from django.conf import settings
from django.db import models
from django.utils import timezone


class OrganizerProfile(models.Model):
    """Represents an Organization account managed by Super Admin."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="organizer_profile",
    )
    organization_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    contact_email = models.EmailField()
    phone_number = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "organizer_profiles"
        ordering = ["-created_at"]

    def __str__(self):
        return self.organization_name

