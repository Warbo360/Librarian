import unittest
from src.model import Library, Book

class TestAddBooksToLibrary(unittest.TestCase):
    def test_add_book(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        lib1 = Library("Fake Library")
        lib1.add_books([book1, book2])
        self.assertIn(book1.book_id, lib1.books)
        self.assertIn(book2.book_id, lib1.books)
        self.assertEqual(book1, lib1.books["BOOK-a1b2c3d4"])
        self.assertEqual(book2, lib1.books["BOOK-XXXX"])

    def test_add_multi_book(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-12345")
        book3 = Book("AnotherFakeBook", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-abcdef")
        book4 = Book("FakeBook4", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        lib1 = Library("Fake Library")
        lib1.add_books([book1, book2])
        lib1.add_books([book3, book4])
        self.assertIn(book1.book_id, lib1.books)
        self.assertIn(book2.book_id, lib1.books)
        self.assertIn(book3.book_id, lib1.books)
        self.assertIn(book4.book_id, lib1.books)
        self.assertEqual(book1, lib1.books["BOOK-a1b2c3d4"])
        self.assertEqual(book2, lib1.books["BOOK-12345"])
        self.assertEqual(book3, lib1.books["BOOK-abcdef"])
        self.assertEqual(book4, lib1.books["BOOK-XXXX"])

    def test_add_book_invalid(self):
        lib1 = Library("Fake Library")
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        with self.assertRaises(AttributeError):
            lib1.add_books([10, book1])

if __name__ == "__main__":
    unittest.main()
