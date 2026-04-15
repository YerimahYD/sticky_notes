"""Models for the sticky notes application."""

from django.db import models
from django.utils import timezone


class Note(models.Model):
    """Represents a single sticky note."""

    COLOUR_CHOICES = [
        ("#fef08a", "Yellow"),
        ("#bbf7d0", "Green"),
        ("#bfdbfe", "Blue"),
        ("#fecaca", "Red"),
        ("#e9d5ff", "Purple"),
        ("#fed7aa", "Orange"),
    ]

    title = models.CharField(max_length=200)
    content = models.TextField()
    colour = models.CharField(
        max_length=10,
        choices=COLOUR_CHOICES,
        default="#fef08a",
    )
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return self.title