"""App configuration for the notes application."""

from django.apps import AppConfig


class NotesConfig(AppConfig):
    """Configuration class for the notes Django app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "notes"