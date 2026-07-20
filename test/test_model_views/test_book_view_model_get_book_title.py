import unittest
from src.model.book import Book
from src.view_models.edit_book_view_model import BookViewModel

class TestBookViewModelGetTitle(unittest.TestCase):
    def test_get_title(self):
        book1 = Book("book1", "path/to/image", None, None)
        book_view_model1 = BookViewModel(book1)
        self.assertEqual(str(book1.title), str(book_view_model1.book.title))
