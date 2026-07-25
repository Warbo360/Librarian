import unittest
from src.model import Library, Book

class TestGetBookLibrary(unittest.TestCase):
    def test_get_one_book(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-12345")
        book3 = Book("AnotherFakeBook", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-abcdef")
        book4 = Book("FakeBook4", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        library1 = Library("Fake Library", books = [book1, book2, book3, book4])
        self.assertEqual(book1, library1.get_book(book1))

    def test_get_multi_books(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-12345")
        book3 = Book("AnotherFakeBook", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-abcdef")
        book4 = Book("FakeBook4", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        library1 = Library("Fake Library", books = [book1, book2, book3, book4])
        self.assertEqual(book1, library1.get_book(book1))
        self.assertEqual(book2, library1.get_book(book2))
        self.assertEqual(book3, library1.get_book(book3))
        self.assertEqual(book4, library1.get_book(book4))

    def test_get_book_not_in_lib(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-12345")
        book3 = Book("AnotherFakeBook", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-abcdef")
        book4 = Book("FakeBook4", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        library1 = Library("Fake Library")
        self.assertEqual(None, library1.get_book(book1))
        self.assertEqual(None, library1.get_book(book2))
        self.assertEqual(None, library1.get_book(book3))
        self.assertEqual(None, library1.get_book(book4))

    def test_get_wrong_type_in_get_book(self):
        library1 = Library("Fake Library")
        with self.assertRaises(AttributeError):
            library1.get_book(10)

if __name__ == "__main__":
    unittest.main()
