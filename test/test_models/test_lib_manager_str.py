import unittest
from src.model.book import Book
from src.model.library import Library
from src.model.library_manager import LibManager

class TestLibManagerStr(unittest.TestCase):
    def test_empty_manager(self):
        lib_man = LibManager()
        self.assertEqual(
            str(lib_man),
            "Empty Library Manager"
        )

    def test_filled_manager(self):
        book1 = Book("book1", "path/to/image", None, None)
        lib1 = Library("lib1", [book1])
        lib_man = LibManager([lib1])
        self.assertEqual(
            str(lib_man),
            """lib1:\n  - book1: path/to/image, None, None\n\n"""
        )


