import unittest
from src.model import Book

class TestBookStr(unittest.TestCase):
    def test_all_optional_set_none(self):
        book1 = Book(
            "BOOK-a1b2c3d4",
            "Book Title Here",
            "path/to/image",
            None,
            None,
            None,
            None
        )
        self.assertEqual(
            repr(book1),
            (
                f"Book"
                f"(id='BOOK-a1b2c3d4', "
                f"title='Book Title Here', "
                f"author=None, "
                f"isbn=None), "
                f"page count=None), "
                f"genres=None"
            ),
            "==== Book strings are not equal ===="
        )

    def test_all_optional_set_not_none(self):
        book1 = Book(
            "BOOK-a1b2c3d4",
            "Book Title Here",
            "path/to/image",
            "123-4-56-789012-3",
            "Fake Author",
            100,
            {"Fantasy, Romance"}
        )
        self.assertEqual(
            repr(book1),
            (
                f"Book"
                f"(id='BOOK-a1b2c3d4', "
                f"title='Book Title Here', "
                f"author='Fake Author', "
                f"isbn='123-4-56-789012-3'), "
                f"page count=100), "
                f"genres=['fantasy, romance']"
            ),
            "==== Book strings are not equal ===="
        )

if __name__ == "__main__":
    unittest.main()
