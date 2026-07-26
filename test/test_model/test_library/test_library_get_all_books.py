import unittest
from src.model import Library, Book

class TestLibraryGetBooks(unittest.TestCase):
    def test_get_books_one(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-12345")
        book3 = Book("AnotherFakeBook", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-abcdef")
        book4 = Book("FakeBook4", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        library1 = Library("Fake Library", books = [book1])
        self.assertEqual([book1], library1.get_all_books())

    def test_get_books_multi(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-12345")
        book3 = Book("AnotherFakeBook", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-abcdef")
        book4 = Book("FakeBook4", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        library1 = Library("Fake Library", books = [book1, book2, book3, book4])
        self.assertEqual([book1, book2, book3, book4], library1.get_all_books())

    def test_get_books_none(self):
        library1 = Library("Fake Library")
        self.assertEqual([], library1.get_all_books())

if __name__ == "__main__":
    unittest.main()
