import unittest
from src.model import LibManager, Library, Book

class TestLibraryManagerStr(unittest.TestCase):
    def test_lib_manager_to_repr(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-123")
        lib1 = Library("lib1", "LIBRARY-123", [book1])
        libman1 = LibManager([lib1])
        self.maxDiff = None
        self.assertEqual(
            repr(libman1),
            f"LibManager("
            f"[Library(lib_id='LIBRARY-123', name='lib1', "
            f"books=[Book(book_id='BOOK-123', title='Book1', author='Fake Author', "
            f"isbn='9780366901180', page_count=100, genres=['fantasy', 'romance'])])])"
        )

    def test_lib_man_no_libs(self):
        libman1 = LibManager()
        self.assertEqual(
            repr(libman1),
            f"LibManager([])"
        )

if __name__ == "__main__":
    unittest.main()
