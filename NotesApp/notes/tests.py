from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Note


class NoteTests(TestCase):
    def setUp(self):
        self.note = Note.objects.create(title="Python lists", body="A list keeps items in order.")

    def test_list_page_shows_the_note(self):
        response = self.client.get(reverse("note_list"))
        self.assertContains(response, "Python lists")

    def test_search_matches_title(self):
        response = self.client.get(reverse("note_list"), {"q": "Python"})
        self.assertContains(response, "Python lists")

    def test_search_matches_body(self):
        response = self.client.get(reverse("note_list"), {"q": "order"})
        self.assertContains(response, "Python lists")

    def test_search_body_excludes_nonmatching_note(self):
        Note.objects.create(title="Unrelated note", body="This talks about Django.")
        response = self.client.get(reverse("note_list"), {"q": "order"})
        self.assertContains(response, "Python lists")
        self.assertNotContains(response, "Unrelated note")

    def test_empty_search_shows_all_notes(self):
        Note.objects.create(title="Django", body="A web framework.")
        response = self.client.get(reverse("note_list"), {"q": ""})
        self.assertContains(response, "Python lists")
        self.assertContains(response, "Django")

    def test_search_without_results_shows_empty_message(self):
        response = self.client.get(reverse("note_list"), {"q": "no matching note"})
        self.assertContains(response, "No notes found.")

    def test_detail_page_shows_the_body(self):
        response = self.client.get(reverse("note_detail", args=[self.note.pk]))
        self.assertContains(response, "A list keeps items in order.")

    def test_can_create_a_note(self):
        self.client.post(reverse("note_create"), {"title": "Django", "body": "A web framework."})
        self.assertTrue(Note.objects.filter(title="Django").exists())

    def test_can_edit_a_note(self):
        url = reverse("note_edit", args=[self.note.pk])
        self.assertContains(self.client.get(url), "Edit note")
        response = self.client.post(url, {"title": "Python tuples", "body": "A tuple cannot change."})
        self.assertRedirects(response, reverse("note_detail", args=[self.note.pk]))
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Python tuples")
        self.assertEqual(self.note.body, "A tuple cannot change.")
        self.assertEqual(Note.objects.count(), 1)

    def test_delete_page_get_does_not_delete(self):
        response = self.client.get(reverse("note_delete", args=[self.note.pk]))
        self.assertContains(response, "Python lists")
        self.assertTrue(Note.objects.filter(pk=self.note.pk).exists())

    def test_delete_post_deletes_the_note(self):
        response = self.client.post(reverse("note_delete", args=[self.note.pk]))
        self.assertRedirects(response, reverse("note_list"))
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())

    @override_settings(AI_PRACTICE_MODE=True)
    def test_summarize_saves_and_shows_the_summary(self):
        response = self.client.post(reverse("note_summarize", args=[self.note.pk]), follow=True)
        self.assertRedirects(response, reverse("note_detail", args=[self.note.pk]))
        self.note.refresh_from_db()
        self.assertEqual(self.note.summary, "Practice mode: the AI answer will appear here.")
        self.assertContains(response, self.note.summary)
