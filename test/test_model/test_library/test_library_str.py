import unittest
from src.model import Library, Book

class TestLibraryStr(unittest.TestCase):
    def test_library_str(self):
        book1 = Book(
            "Book Title Here",
            "image/to/path",
            "9780141439518",
            "Fake Author",
            100,
            {"Romance", "Mystery"},
            "BOOK-a1b2c3d4"
        )
        lib1 = Library(
            "Library Name",
            "LIBRARY-a1b2c3d4",
            [book1]
        )
        self.assertEqual(
            str(lib1),
            str(
                f"\nLibrary ID: LIBRARY-a1b2c3d4\n"
                f"Library Name: Library Name\n"
                f"Books:\n"
                    f" - Book ID: BOOK-a1b2c3d4, "
                    f"Title: Book Title Here, "
                    f"Author: Fake Author, "
                    f"ISBN: 978-0-141-43951-8, "
                    f"Page Count: 100, "
                    f"Genres: ['mystery', 'romance'], "
                    f"Image File: image/to/path"
            )
        )

if __name__ == "__main__":
    unittest.main()
