from django.test import TestCase
from django.urls import reverse

from core.models import Book


class BookEditTests(TestCase):
    def setUp(self):
        self.book = Book.objects.create(
            title='Original title',
            author='Original author',
            isbn='9780000000001',
            category='Fiction',
            publication_year=2020,
            availability='available',
        )
        self.url = reverse('book_edit', args=[self.book.id])

    def test_edit_page_displays_existing_book_values(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'value="Original title"')
        self.assertContains(response, 'value="Original author"')

    def test_home_lists_books_with_edit_links(self):
        response = self.client.get(reverse('home'))

        self.assertContains(response, 'Original title')
        self.assertContains(response, self.url)

    def test_valid_post_updates_existing_book(self):
        response = self.client.post(self.url, {
            'title': 'Updated title',
            'author': 'Updated author',
            'isbn': self.book.isbn,
            'category': 'Non-fiction',
            'publication_year': 2024,
            'availability': 'borrowed',
        })

        self.assertRedirects(response, reverse('home'))
        self.assertEqual(Book.objects.count(), 1)
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, 'Updated title')
        self.assertEqual(self.book.author, 'Updated author')

    def test_invalid_post_keeps_edit_form_and_does_not_change_book(self):
        response = self.client.post(self.url, {
            'title': '',
            'author': 'Updated author',
            'isbn': self.book.isbn,
            'category': 'Non-fiction',
            'publication_year': 2024,
            'availability': 'borrowed',
        })

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required.')
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, 'Original title')
        self.assertEqual(Book.objects.count(), 1)

    def test_unknown_book_returns_not_found(self):
        response = self.client.get(reverse('book_edit', args=[999]))

        self.assertEqual(response.status_code, 404)
