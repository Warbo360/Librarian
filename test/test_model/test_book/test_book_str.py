import unittest
from src.model import Book

class TestBookStr(unittest.TestCase):
    def test_all_optional_set_none(self):
        book1 = Book(
            "Book Title Here",
            "path/to/image",
            None,
            None,
            None,
            None,
            "BOOK-a1b2c3d4",
        )
        self.assertEqual(
            str(book1),
            (
                f"Book ID: BOOK-a1b2c3d4, "
                f"Title: Book Title Here, "
                f"Author: None, "
                f"ISBN: None, "
                f"Page Count: None, "
                f"Genres: None, "
                f"Image File: path/to/image"
            ),
            "==== Book strings are not equal ===="
        )

    def test_all_optional_set_not_none(self):
        book1 = Book(
            "Book Title Here",
            "path/to/image",
            "9780141439518",
            "Fake Author",
            100,
            {"Fantasy, Romance"},
            "BOOK-a1b2c3d4",
        )
        self.assertEqual(
            str(book1),
            (
                f"Book ID: BOOK-a1b2c3d4, "
                f"Title: Book Title Here, "
                f"Author: Fake Author, "
                f"ISBN: 978-0-141-43951-8, "
                f"Page Count: 100, "
                f"Genres: ['fantasy, romance'], "
                f"Image File: path/to/image"
            ),
            "==== Book strings are not equal ===="
        )

if __name__ == "__main__":
    unittest.main()
