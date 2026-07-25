import unittest
from src.model import Library, Book

class TestAddBookToLibrary(unittest.TestCase):
    def test_add_book(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        # book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'})
        lib1 = Library("Fake Library")
        lib1.add_book(book1)
        self.assertIn(book1.book_id, lib1.books)
        self.assertEqual(book1, lib1.books["BOOK-a1b2c3d4"])

    def test_add_multi_book(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-12345")
        lib1 = Library("Fake Library")
        lib1.add_book(book1)
        lib1.add_book(book2)
        self.assertIn(book1.book_id, lib1.books)
        self.assertIn(book2.book_id, lib1.books)
        self.assertEqual(book1, lib1.books["BOOK-a1b2c3d4"])
        self.assertEqual(book2, lib1.books["BOOK-12345"])

    def test_add_book_invalid(self):
        lib1 = Library("Fake Library")
        with self.assertRaises(AttributeError):
            lib1.add_book(10)

if __name__ == "__main__":
    unittest.main()
