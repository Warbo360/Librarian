import unittest
from src.model.book import Book
from src.model.library import Library
from src.model.library_manager import LibManager

class TestLibManagerStr(unittest.TestCase):
    def test_empty_manager(self):
        lib_man = LibManager()
        self.assertEqual(
            str(lib_man),
            "\n| ====== Empty Library Manager ====== |\n"
        )

    def test_filled_manager(self):
        book1 = Book("book1", "path/to/image", None, None)
        lib1 = Library("lib1", [book1])
        lib_man = LibManager([lib1])
        self.assertEqual(
            str(lib_man),
            (
                f"\n\n+------ Start of this set of libraries ------+\n\n"
                f"lib1:\n"
                f"  - book1: path/to/image, None, None\n"
                f"\n+------ End of this set of libraries ------+\n\n"
            )
        )


