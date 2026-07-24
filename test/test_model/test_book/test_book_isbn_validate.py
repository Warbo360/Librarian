import unittest
from src.model import Book

class TestBookISBNValidate(unittest.TestCase):
    def test_valid_isbn_13(self):
        book1 = Book(
            "Title Here",
            "path/to/image",
            "9780141439518",
            "Fake Author",
            100,
            {"Romance", "Fantasy"},
        )

    def test_valid_isbn_10_x(self):
        book1 = Book(
            "Title Here",
            "path/to/image",
            "156881111X",
            "Fake Author",
            100,
            {"Romance", "Fantasy"},
        )

    def test_valid_isbn_10(self):
        book1 = Book(
            "Title Here",
            "path/to/image",
            "0201633612",
            "Fake Author",
            100,
            {"Romance", "Fantasy"},
        )

    def test_invalid_isbn_len(self):
        with self.assertRaises(ValueError):
            book1 = Book(
                "Title Here",
                "path/to/image",
                "780141439518",
                "Fake Author",
                100,
                {"Romance", "Fantasy"},
            )

    def test_invalid_isbn_alpha(self):
        with self.assertRaises(ValueError):
            book1 = Book(
                "Title Here",
                "path/to/image",
                "978b141439518",
                "Fake Author",
                100,
                {"Romance", "Fantasy"},
            )

    def test_invalid_isbn_10_checksum(self):
        with self.assertRaises(ValueError):
            book1 = Book(
                "Title Here",
                "path/to/image",
                "0306406159",
                "Fake Author",
                100,
                {"Romance", "Fantasy"},
            )

    def test_invalid_isbn_13_checksum(self):
        with self.assertRaises(ValueError):
            book1 = Book(
                "Title Here",
                "path/to/image",
                "9780306406156",
                "Fake Author",
                100,
                {"Romance", "Fantasy"},
            )

if __name__ == "__main__":
    unittest.main()
