import unittest
from src.model import LibManager, Library, Book

class TestLibraryManagerStr(unittest.TestCase):
    def test_lib_manager_to_string(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-123")
        lib1 = Library("lib1", "LIBRARY-123", [book1])
        libman1 = LibManager([lib1])
        self.assertEqual(
            str(libman1),
            f"\n+====================================== Libraries ==================================================+\n"
            f"\nLibrary ID: LIBRARY-123\n"
            f"Library Name: lib1\n"
            f"Books:\n"
            f" - Book ID: BOOK-123, Title: Book1, Author: Fake Author, ISBN: 978-0-366-90118-0, Page Count: 100, "
            f"Genres: ['fantasy', 'romance'], Image File: path/to/image\n"
            f"\n+===================================================================================================+\n"
        )

    def test_lib_man_no_libs(self):
        libman1 = LibManager()
        self.assertEqual(
            str(libman1),
            f"\n+====================================== Libraries ==================================================+\n"
            f"\n+************************************* No Libraries ************************************************+\n"
            f"\n+===================================================================================================+\n"
        )

    def test_lib_man_lib_w_no_books(self):
        lib1 = Library("lib1", "LIBRARY-123")
        libman1 = LibManager([lib1])
        self.assertEqual(
            str(libman1),
            f"\n+====================================== Libraries ==================================================+\n"
            f"\nLibrary ID: LIBRARY-123\n"
            f"Library Name: lib1\n"
            f"Books:\n"
            f" - None\n"
            f"\n+===================================================================================================+\n"
        )

    def test_lib_man_multi_libs_and_books(self):
        book1 = Book("Book1", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-1")
        book2 = Book("Book2", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-2")
        book3 = Book("Book3", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-3")
        book4 = Book("Book4", "path/to/image", "9780366901180", "Fake Author", 100, {"romance", "fantasy"}, "BOOK-4")
        lib1 = Library("lib1", "LIBRARY-1", [book1])
        lib2 = Library("lib2", "LIBRARY-2", [book2])
        lib3 = Library("lib3", "LIBRARY-3", [book3])
        lib4 = Library("lib4", "LIBRARY-4", [book4])
        libman1 = LibManager([lib1, lib2, lib3, lib4])
        self.assertEqual(
            str(libman1),
            f"\n+====================================== Libraries ==================================================+\n"
            f"\nLibrary ID: LIBRARY-1\n"
            f"Library Name: lib1\n"
            f"Books:\n"
            f" - Book ID: BOOK-1, Title: Book1, Author: Fake Author, ISBN: 978-0-366-90118-0, Page Count: 100, "
            f"Genres: ['fantasy', 'romance'], Image File: path/to/image\n"
            f"\nLibrary ID: LIBRARY-2\n"
            f"Library Name: lib2\n"
            f"Books:\n"
            f" - Book ID: BOOK-2, Title: Book2, Author: Fake Author, ISBN: 978-0-366-90118-0, Page Count: 100, "
            f"Genres: ['fantasy', 'romance'], Image File: path/to/image\n"
            f"\nLibrary ID: LIBRARY-3\n"
            f"Library Name: lib3\n"
            f"Books:\n"
            f" - Book ID: BOOK-3, Title: Book3, Author: Fake Author, ISBN: 978-0-366-90118-0, Page Count: 100, "
            f"Genres: ['fantasy', 'romance'], Image File: path/to/image\n"
            f"\nLibrary ID: LIBRARY-4\n"
            f"Library Name: lib4\n"
            f"Books:\n"
            f" - Book ID: BOOK-4, Title: Book4, Author: Fake Author, ISBN: 978-0-366-90118-0, Page Count: 100, "
            f"Genres: ['fantasy', 'romance'], Image File: path/to/image\n"
            f"\n+===================================================================================================+\n"
        )

if __name__ == "__main__":
    unittest.main()
