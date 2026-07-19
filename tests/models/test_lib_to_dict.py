import unittest
from src.model.library import Library
from src.model.book import Book

class TestLibToDict(unittest.TestCase):
    def test_empty_lib_to_dict(self):
        empty_lib = Library("Empty Lib")
        empty_lib_dict = {
            "name": "Empty Lib",
            "books": None
        }
        self.assertEqual(empty_lib.to_dict(), empty_lib_dict)

    def test_one_el_lib_to_dict(self):
        lib = Library(
            "Test Lib",
            [
                Book("Book1", "path/to/image", None, None)
            ]
        )
        lib_dict = {
            "name": "Test Lib",
            "books": [
                {
                    "title": "Book1",
                    "image_path": "path/to/image",
                    "isbn": None,
                    "author": None
                }
            ]
        }
        self.assertEqual(lib.to_dict(), lib_dict)

    def test_multi_book_lib_to_dict(self):
        lib = Library(
            "Test Lib",
            [
                Book("Book1", "path/to/image", None, None),
                Book("Book2", "path/to/image", "123", "Fake Author")
            ]
        )
        lib_dict = {
            "name": "Test Lib",
            "books": [
                {
                    "title": "Book1",
                    "image_path": "path/to/image",
                    "isbn": None,
                    "author": None
                },
                {
                    "title": "Book2",
                    "image_path": "path/to/image",
                    "isbn": "123",
                    "author": "Fake Author"
                }
            ]
        }
        self.assertEqual(lib.to_dict(), lib_dict)

if __name__ == "__main__":
    unittest.main()
