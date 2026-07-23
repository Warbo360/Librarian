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
            "BOOK-a1b2c3d4"
        )
        self.assertEqual(
            repr(book1),
            (
                f"Book"
                f"(book_id='BOOK-a1b2c3d4', "
                f"title='Book Title Here', "
                f"author=None, "
                f"isbn=None, "
                f"page_count=None, "
                f"genres=None)"
            ),
            "==== Book strings are not equal ===="
        )

    def test_all_optional_set_not_none(self):
        book1 = Book(
            "Book Title Here",
            "path/to/image",
            "123-4-56-789012-3",
            "Fake Author",
            100,
            {"Fantasy, Romance"},
            "BOOK-a1b2c3d4"
        )
        self.assertEqual(
            repr(book1),
            (
                f"Book"
                f"(book_id='BOOK-a1b2c3d4', "
                f"title='Book Title Here', "
                f"author='Fake Author', "
                f"isbn='123-4-56-789012-3', "
                f"page_count=100, "
                f"genres=['fantasy, romance'])"
            ),
            "==== Book strings are not equal ===="
        )

if __name__ == "__main__":
    unittest.main()
