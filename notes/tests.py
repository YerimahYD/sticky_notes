"""Unit tests for the sticky notes application."""

from django.test import TestCase, Client
from django.urls import reverse
from .models import Note


class NoteModelTest(TestCase):
    """UC1 - Test the Note model."""

    def setUp(self):
        self.note = Note.objects.create(
            title="Test Note",
            content="This is a test note.",
            colour="#fef08a",
        )

    def test_note_is_created_successfully(self):
        self.assertEqual(self.note.title, "Test Note")

    def test_note_str_returns_title(self):
        self.assertEqual(str(self.note), "Test Note")

    def test_note_default_colour_is_yellow(self):
        note = Note.objects.create(
            title="Yellow Note",
            content="Default colour test."
        )
        self.assertEqual(note.colour, "#fef08a")

    def test_note_created_at_is_set(self):
        self.assertIsNotNone(self.note.created_at)

    def test_note_updated_at_is_set(self):
        self.assertIsNotNone(self.note.updated_at)


class NoteListViewTest(TestCase):
    """UC2 - Test viewing the list of notes."""

    def setUp(self):
        self.client = Client()
        Note.objects.create(
            title="First Note",
            content="First content."
        )
        Note.objects.create(
            title="Second Note",
            content="Second content."
        )

    def test_list_view_returns_200(self):
        response = self.client.get(reverse("note-list"))
        self.assertEqual(response.status_code, 200)

    def test_list_view_uses_correct_template(self):
        response = self.client.get(reverse("note-list"))
        self.assertTemplateUsed(response, "notes/note_list.html")

    def test_list_view_shows_all_notes(self):
        response = self.client.get(reverse("note-list"))
        self.assertEqual(len(response.context["notes"]), 2)

    def test_search_filters_notes_by_title(self):
        response = self.client.get(
            reverse("note-list"), {"q": "First"}
        )
        self.assertEqual(len(response.context["notes"]), 1)

    def test_search_with_no_match_returns_empty(self):
        response = self.client.get(
            reverse("note-list"), {"q": "xyzzy"}
        )
        self.assertEqual(len(response.context["notes"]), 0)


class NoteCreateViewTest(TestCase):
    """UC3 - Test creating a new note."""

    def setUp(self):
        self.client = Client()

    def test_create_view_returns_200(self):
        response = self.client.get(reverse("note-create"))
        self.assertEqual(response.status_code, 200)

    def test_create_view_uses_correct_template(self):
        response = self.client.get(reverse("note-create"))
        self.assertTemplateUsed(response, "notes/note_form.html")

    def test_create_note_saves_to_database(self):
        self.client.post(reverse("note-create"), {
            "title": "New Note",
            "content": "New content.",
            "colour": "#fef08a",
        })
        self.assertEqual(Note.objects.count(), 1)

    def test_create_note_redirects_after_save(self):
        response = self.client.post(reverse("note-create"), {
            "title": "New Note",
            "content": "New content.",
            "colour": "#fef08a",
        })
        self.assertRedirects(response, reverse("note-list"))

    def test_create_note_with_empty_title_fails(self):
        response = self.client.post(reverse("note-create"), {
            "title": "",
            "content": "No title.",
            "colour": "#fef08a",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 0)


class NoteUpdateViewTest(TestCase):
    """UC4 - Test updating an existing note."""

    def setUp(self):
        self.client = Client()
        self.note = Note.objects.create(
            title="Original Title",
            content="Original content.",
            colour="#fef08a",
        )

    def test_update_view_returns_200(self):
        response = self.client.get(
            reverse("note-update", kwargs={"pk": self.note.pk})
        )
        self.assertEqual(response.status_code, 200)

    def test_update_changes_title(self):
        self.client.post(
            reverse("note-update", kwargs={"pk": self.note.pk}),
            {
                "title": "Updated Title",
                "content": "Original content.",
                "colour": "#fef08a",
            }
        )
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated Title")

    def test_update_redirects_after_save(self):
        response = self.client.post(
            reverse("note-update", kwargs={"pk": self.note.pk}),
            {
                "title": "Updated Title",
                "content": "Updated content.",
                "colour": "#bbf7d0",
            }
        )
        self.assertRedirects(response, reverse("note-list"))


class NoteDeleteViewTest(TestCase):
    """UC5 - Test deleting a note."""

    def setUp(self):
        self.client = Client()
        self.note = Note.objects.create(
            title="Note to Delete",
            content="Will be deleted.",
            colour="#fecaca",
        )

    def test_delete_view_returns_200(self):
        response = self.client.get(
            reverse("note-delete", kwargs={"pk": self.note.pk})
        )
        self.assertEqual(response.status_code, 200)

    def test_delete_removes_note_from_database(self):
        self.client.post(
            reverse("note-delete", kwargs={"pk": self.note.pk})
        )
        self.assertEqual(Note.objects.count(), 0)

    def test_delete_redirects_after_deletion(self):
        response = self.client.post(
            reverse("note-delete", kwargs={"pk": self.note.pk})
        )
        self.assertRedirects(response, reverse("note-list"))
