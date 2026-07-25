import unittest
from src.model import Library, Book

class TestRemoveBookLibrary(unittest.TestCase):
    def test_remove_one_book(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        lib1 = Library("Fake Library", books = [book1, book2])
        self.assertEqual([book1, book2], lib1.remove_books([book1, book2]))
        self.assertNotIn(book1.book_id, lib1.books)
        self.assertNotIn(book2.book_id, lib1.books)

    def test_remove_multi_books(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        book3 = Book("AnotherFakeBook", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-abcdef")
        book4 = Book("FakeBook4", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-CCCC")
        lib1 = Library("Fake Library", books = [book1, book2, book3, book4])
        self.assertEqual([book1, book2], lib1.remove_books([book1, book2]))
        self.assertEqual([book3, book4], lib1.remove_books([book3, book4]))
        self.assertNotIn(book1.book_id, lib1.books)
        self.assertNotIn(book2.book_id, lib1.books)
        self.assertNotIn(book3.book_id, lib1.books)
        self.assertNotIn(book4.book_id, lib1.books)

    def test_remove_book_not_in_lib(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        book3 = Book("AnotherFakeBook", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-abcdef")
        book4 = Book("FakeBook4", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-CCCC")
        lib1 = Library("Fake Library", books = [book1, book2])
        self.assertEqual([book1, book2], lib1.remove_books([book1, book2]))
        self.assertEqual([], lib1.remove_books([book3, book4]))
        self.assertNotIn(book1.book_id, lib1.books)
        self.assertNotIn(book2.book_id, lib1.books)
        self.assertNotIn(book3.book_id, lib1.books)
        self.assertNotIn(book4.book_id, lib1.books)

    def test_remove_non_book_raise_error(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        lib1 = Library("Fake Library", books = [book1, book2])
        with self.assertRaises(AttributeError):
            lib1.remove_books([book1, 10])
            lib1.remove_books([book2, "string"])

if __name__ == "__main__":
    unittest.main()
