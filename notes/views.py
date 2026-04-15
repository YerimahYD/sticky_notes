"""Views for the sticky notes application."""

from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from .models import Note
from .forms import NoteForm


class NoteListView(ListView):
    """Display all sticky notes on the home page."""

    model = Note
    template_name = "notes/note_list.html"
    context_object_name = "notes"

    def get_queryset(self):
        query = self.request.GET.get("q", "").strip()
        if query:
            return Note.objects.filter(title__icontains=query)
        return Note.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "")
        return context


class NoteDetailView(DetailView):
    """Display the full content of a single note."""

    model = Note
    template_name = "notes/note_detail.html"
    context_object_name = "note"


class NoteCreateView(CreateView):
    """Render the create form and save a new note on POST."""

    model = Note
    form_class = NoteForm
    template_name = "notes/note_form.html"
    success_url = reverse_lazy("note-list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Add New Note"
        return context


class NoteUpdateView(UpdateView):
    """Render the edit form pre-populated with existing data."""

    model = Note
    form_class = NoteForm
    template_name = "notes/note_form.html"
    success_url = reverse_lazy("note-list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Edit Note"
        return context


class NoteDeleteView(DeleteView):
    """Ask for confirmation then delete the note."""

    model = Note
    template_name = "notes/note_confirm_delete.html"
    context_object_name = "note"
    success_url = reverse_lazy("note-list")