"""Forms for the sticky notes application."""

from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    """Form for creating and editing sticky notes."""

    class Meta:
        model = Note
        fields = ["title", "content", "colour"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-input",
                    "placeholder": "Note title...",
                    "autofocus": True,
                }
            ),
            "content": forms.Textarea(
                attrs={
                    "class": "form-textarea",
                    "placeholder": "Write your note here...",
                    "rows": 6,
                }
            ),
            "colour": forms.Select(
                attrs={"class": "form-select"}
            ),
        }
        labels = {
            "title": "Title",
            "content": "Content",
            "colour": "Note Colour",
        }