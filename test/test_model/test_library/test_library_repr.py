import unittest
from src.model import Library, Book

# TODO: Finished writing tests for this after going back and finishing ISBN validation related steps for Book class
# including tests
class TestLibraryRepr(unittest.TestCase):
    def test_library_repr(self):
        book1 = Book(
            "Book Title Here",
            "image/to/path",
            "9780141439518",
            "Fake Author",
            100,
            {"Romance", "Mystery"},
            "BOOK-a1b2c3d4"
        )
        lib1 = Library(
            "Library Name",
            "LIBRARY-a1b2c3d4",
            [book1]
        )
        self.assertEqual(
            repr(lib1),
            "Library(lib_id='LIBRARY-a1b2c3d4', name='Library Name', books=[Book(book_id='BOOK-a1b2c3d4', title='Book Title Here', "
            "author='Fake Author', isbn='9780141439518', page_count=100, genres=['mystery', 'romance'])])"
        )
