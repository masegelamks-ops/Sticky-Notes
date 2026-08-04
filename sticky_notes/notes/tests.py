from urllib import response
from django.test import TestCase
from .models import Note, Author
from django.urls import reverse


class NoteModelTest(TestCase):
    '''Test case for the Note model.'''
    def setUp(self):
        self.author = Author.objects.create(name='John Doe',
                                            email='john.doe@example.com')
        self.note = Note.objects.create(
            title='Test Note',
            content='This is a test note.',
            author=self.author
        )

    def test_note_has_title(self):
        '''Test that the note has a title.'''
        self.assertEqual(self.note.title, 'Test Note')

    def test_note_has_content(self):
        '''Test that the note has content.'''
        self.assertEqual(self.note.content, 'This is a test note.')

    def test_note_has_author(self):
        '''Test that the note has an author.'''
        self.assertEqual(self.note.author, self.author)


class modelTestCase(TestCase):
    '''Test case for the Note model and its views.'''
    def setUp(self):
        self.author = Author.objects.create(name='Jane Doe',
                                            email='jane.doe@example.com')
        Note.objects.create(title='Note 1', content='Content 1',
                            author=self.author)

    def test_note_creation(self):
        '''Test that a note can be created and retrieved from the database.'''
        note = Note.objects.get(title='Note 1')
        self.assertEqual(note.content, 'Content 1')
        self.assertEqual(note.author.name, 'Jane Doe')
        self.assertEqual(note.author.email, 'jane.doe@example.com')

    def test_note_str_method(self):
        '''Test the string representation of the Note model.'''
        note = Note.objects.get(title='Note 1')
        self.assertEqual(str(note), 'Note 1')

    def test_note_list_view(self):
        '''Test the note list view.'''
        response = self.client.get(reverse('note_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Note 1')

    def test_note_detail_view(self):
        '''Test the note detail view.'''
        note = Note.objects.get(title='Note 1')
        response = self.client.get(reverse('note_detail', args=[note.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Content 1')

    def test_note_update_view(self):
        '''Test the note update view.'''
        note = Note.objects.get(title='Note 1')
        response = self.client.post(reverse('note_update', args=[note.id]), {
            'title': 'Updated Note',
            'content': 'Updated Content',
            'author': self.author.id
        })
        self.assertEqual(response.status_code, 302)
        # Redirect after successful update
        updated_note = Note.objects.get(id=note.id)
        self.assertEqual(updated_note.title, 'Updated Note')
        self.assertEqual(updated_note.content, 'Updated Content')

    def test_note_delete_view(self):
        '''Test the note delete view.'''
        note = Note.objects.get(title='Note 1')
        response = self.client.post(reverse('note_delete',
                                            args=[note.id]))
        self.assertEqual(response.status_code, 302)
        # Redirect after successful delete
        with self.assertRaises(Note.DoesNotExist):
            Note.objects.get(id=note.id)
    self.assertContains(response, 'Jane Doe')
    # Check if the author's name is present in the response
