import unittest
from src.model import Book

class TestBookToDict(unittest.TestCase):
    def test_to_dict_all_optional_none(self):
        book1 = Book(
            "Book Title Here",
            "path/to/image",
            None,
            None,
            None,
            None,
            "BOOK-a1b2c3d4"
        )
        book_dict = {
            "book_id": "BOOK-a1b2c3d4",
            "title": "Book Title Here",
            "image_path": "path/to/image",
            "isbn": None,
            "author": None,
            "page_count": None,
            "genres": None
        }
        self.assertEqual(book1.to_dict(), book_dict)

    def test_to_dict_all_optional_set(self):
        book1 = Book(
            "Book Title Here",
            "path/to/image",
            "123-4-56-789012-3",
            "Fake Author",
            100,
            {"Fantasy, Romance"},
            "BOOK-a1b2c3d4"
        )
        book_dict = {
            "book_id": "BOOK-a1b2c3d4",
            "title": "Book Title Here",
            "image_path": "path/to/image",
            "isbn": "123-4-56-789012-3",
            "author": "Fake Author",
            "page_count": 100,
            "genres": ['fantasy, romance']
        }
        self.assertEqual(book1.to_dict(), book_dict)

if __name__ == "__main__":
    unittest.main()
