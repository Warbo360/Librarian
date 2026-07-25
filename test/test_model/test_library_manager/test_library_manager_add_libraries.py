import unittest
from src.model import LibManager, Library, Book

class TestLibManAddLib(unittest.TestCase):
    def test_add_one_lib(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-1")
        book2 = Book("Book2", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-2")
        lib1 = Library("lib1", "LIBRARY-1", [book1])
        lib2 = Library("lib2", "LIBRARY-2", [book2])
        libman1 = LibManager()
        libman1.add_libraries([lib1, lib2])
        self.assertIn(lib1.lib_id, libman1.libraries)
        self.assertIn(lib2.lib_id, libman1.libraries)
        self.assertEqual(lib1, libman1.libraries["LIBRARY-1"])
        self.assertEqual(lib2, libman1.libraries["LIBRARY-2"])

    def test_add_multi_lib(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-1")
        book2 = Book("Book2", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-2")
        book3 = Book("Book3", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-3")
        book4 = Book("Book4", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-4")
        lib1 = Library("lib1", "LIBRARY-1", [book1])
        lib2 = Library("lib2", "LIBRARY-2", [book2])
        lib3 = Library("lib3", "LIBRARY-3", [book3])
        lib4 = Library("lib4", "LIBRARY-4", [book4])
        libman1 = LibManager()
        libman1.add_libraries([lib1, lib2])
        libman1.add_libraries([lib3, lib4])
        self.assertIn(lib1.lib_id, libman1.libraries)
        self.assertIn(lib2.lib_id, libman1.libraries)
        self.assertIn(lib3.lib_id, libman1.libraries)
        self.assertIn(lib4.lib_id, libman1.libraries)
        self.assertEqual(lib1, libman1.libraries["LIBRARY-1"])
        self.assertEqual(lib2, libman1.libraries["LIBRARY-2"])
        self.assertEqual(lib3, libman1.libraries["LIBRARY-3"])
        self.assertEqual(lib4, libman1.libraries["LIBRARY-4"])

    def test_invalid_add(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-1")
        lib1 = Library("lib1", "LIBRARY-1", [book1])
        libman1 = LibManager()
        with self.assertRaises(AttributeError):
            libman1.add_libraries([lib1, 10])
            libman1.add_libraries([lib1, "string"])
            libman1.add_libraries([lib1, 3.13])

if __name__ == "__main__":
    unittest.main()
