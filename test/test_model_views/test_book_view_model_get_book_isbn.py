import unittest
from src.model import Book
from src.view_models import BookViewModel

class TestBookViewModelGetISBN(unittest.TestCase):
    def test_book_view_model_get_isbn(self):
        book1 = Book("book1", "path/to/image", "123", None)
        book_view_model1 = BookViewModel(book1)
        self.assertEqual(book1.author, book_view_model1.book.author)

    def test_book_view_model_get_isbn_none(self):
        book1 = Book("book1", "path/to/image", None, None)
        book_view_model1 = BookViewModel(book1)
        self.assertEqual(book1.author, book_view_model1.book.author)
