import unittest
from src.model.book import Book

class TestBookToDict(unittest.TestCase):
    def test_save_to_json(self):
        book1 = Book(
            "Book 1",
            "image/to/path",
            None,
            None
        )
        self.assertEqual(
            book1.to_dict(),
            {
                "title": "Book 1",
                "image_path": "image/to/path",
                "isbn": None,
                "author": None
            }
        )

    def test_save_to_json_non_none(self):
        book1 = Book(
            "Book 1",
            "image/to/path",
            "123",
            "Fake Author"
        )
        self.assertEqual(
            book1.to_dict(),
            {
                "title": "Book 1",
                "image_path": "image/to/path",
                "isbn": "123",
                "author": "Fake Author"
            }
        )

if __name__ == "__main__":
    unittest.main()
