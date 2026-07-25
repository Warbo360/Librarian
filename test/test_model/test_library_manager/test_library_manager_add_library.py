import unittest
from src.model import LibManager, Library, Book

class TestLibManAddLib(unittest.TestCase):
    def test_add_one_lib(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-123")
        lib1 = Library("lib1", "LIBRARY-123", [book1])
        libman1 = LibManager()
        libman1.add_library(lib1)
        self.assertIn(lib1.lib_id, libman1.libraries)
        self.assertEqual(lib1, libman1.libraries["LIBRARY-123"])

    def test_add_multi_lib(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-1")
        book2 = Book("Book2", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-2")
        lib1 = Library("lib1", "LIBRARY-1", [book1])
        lib2 = Library("lib2", "LIBRARY-2", [book2])
        libman1 = LibManager()
        libman1.add_library(lib1)
        libman1.add_library(lib2)
        self.assertIn(lib1.lib_id, libman1.libraries)
        self.assertIn(lib2.lib_id, libman1.libraries)
        self.assertEqual(lib1, libman1.libraries["LIBRARY-1"])
        self.assertEqual(lib2, libman1.libraries["LIBRARY-2"])

    def test_invalid_add(self):
        libman1 = LibManager()
        with self.assertRaises(AttributeError):
            libman1.add_library("string")
            libman1.add_library(10)
            libman1.add_library(3.14)

if __name__ == "__main__":
    unittest.main()
