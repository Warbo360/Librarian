import unittest
from src.model.book import Book
from src.model.library import Library

class TestLibFromDict(unittest.TestCase):
    def test_empty_lib_dict(self):
        lib_dict = {
            "name": "test lib",
            "books": None
        }
        lib = Library("test lib")
        self.assertEqual(str(Library.from_dict(lib_dict)), str(lib))

    def test_one_book_lib_from_dict(self):
        lib_dict = {
            "name": "test lib",
            "books": [
                {
                    "title": "book1",
                    "image_path": "path/to/image",
                    "isbn": None,
                    "author": None
                }
            ]
        }
        book1 = Book("book1", "path/to/image", None, None)
        lib = Library("test lib", [book1])
        self.assertEqual(str(Library.from_dict(lib_dict)), str(lib))
