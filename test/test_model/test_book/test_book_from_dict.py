import unittest
from src.model import Book

class TestBookFromDict(unittest.TestCase):
    def test_all_optional_set(self):
        book_dict = {
            "book_id": "BOOK-a1b2c3d4",
            "title": "BOOK TITLE",
            "image_path": "path/to/image",
            "isbn": "123-4-56-789012-3",
            "author": "fake author",
            "page_count": 100,
            "genres": ["fantasy", "romance"]
        }
        book1 = Book(
            "BOOK-a1b2c3d4",
            "BOOK TITLE",
            "path/to/image",
            "123-4-56-789012-3",
            "fake author",
            100,
            {"Fantasy", "Romance"}
        )
        self.assertEqual(str(Book.from_dict(book_dict)), str(book1))

    def test_all_optional_none(self):
        book_dict = {
            "book_id": "BOOK-a1b2c3d4",
            "title": "BOOK TITLE",
            "image_path": "path/to/image",
            "isbn": None,
            "author": None,
            "page_count": None,
            "genres": None
        }
        book1 = Book(
            "BOOK-a1b2c3d4",
            "BOOK TITLE",
            "path/to/image",
        )
        self.assertEqual(str(Book.from_dict(book_dict)), str(book1))

if __name__ == "__main__":
    unittest.main()
