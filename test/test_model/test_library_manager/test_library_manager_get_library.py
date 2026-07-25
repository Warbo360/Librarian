import unittest
from src.model import LibManager, Library, Book

class TestLibManGetLib(unittest.TestCase):
    def test_get_one_lib(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-1")
        book2 = Book("Book2", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-2")
        lib1 = Library("lib1", "LIBRARY-1", [book1, book2])
        libman1 = LibManager([lib1])
        self.assertEqual(lib1, libman1.get_library(lib1))
        self.assertIn(lib1.lib_id, libman1.libraries)

    def test_get_multi_lib(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-1")
        book2 = Book("Book2", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-2")
        book3 = Book("Book3", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-3")
        book4 = Book("Book4", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-4")
        lib1 = Library("lib1", "LIBRARY-1", [book1])
        lib2 = Library("lib2", "LIBRARY-2", [book2])
        lib3 = Library("lib3", "LIBRARY-3", [book3])
        lib4 = Library("lib4", "LIBRARY-4", [book4])
        libman1 = LibManager([lib1, lib2, lib3, lib4])
        self.assertEqual(lib1, libman1.get_library(lib1))
        self.assertEqual(lib2, libman1.get_library(lib2))
        self.assertEqual(lib3, libman1.get_library(lib3))
        self.assertEqual(lib4, libman1.get_library(lib4))
        self.assertIn(lib1.lib_id, libman1.libraries)
        self.assertIn(lib2.lib_id, libman1.libraries)
        self.assertIn(lib3.lib_id, libman1.libraries)
        self.assertIn(lib4.lib_id, libman1.libraries)

    def test_invalid_get(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-1")
        lib1 = Library("lib1", "LIBRARY-1", [book1])
        libman1 = LibManager()
        with self.assertRaises(AttributeError):
            libman1.get_library(10)
            libman1.get_library("string")
            libman1.get_library(3.13)

if __name__ == "__main__":
    unittest.main()
