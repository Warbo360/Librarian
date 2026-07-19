import unittest
from src.model.book import Book

class TestBookFromDict(unittest.TestCase):
    def test_book_from_dict(self):
        book1 = Book("Fake Title", "path/to/image", None, None)
        book_dict = {
            "title": "Fake Title",
            "image_path": "path/to/image",
            "isbn": None,
            "author": None
        }
        self.assertEqual(
            str(book1),
            str(Book.from_dict(book_dict))
        )

    def test_book_from_dict_no_nones(self):
        book1 = Book("Fake Title", "path/to/image", "123", "Fake Author")
        book_dict = {
            "title": "Fake Title",
            "image_path": "path/to/image",
            "isbn": "123",
            "author": "Fake Author"
        }
        self.assertEqual(
            str(book1),
            str(Book.from_dict(book_dict))
        )

if __name__ == "__main__":
    unittest.main()
