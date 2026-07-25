import unittest
from src.model import Library, Book

class TestLibraryToDict(unittest.TestCase):
    def test_library_to_dict(self):
        book1 = Book("BookTitle", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-a1b2c3d4")
        book2 = Book("FakeBook", "path/to/image", "9780366901180", "FakeAuthor", 100, None, "BOOK-12345")
        book3 = Book("AnotherFakeBook", "path/to/image", "9780141439518", "FakeAuthor", 100, {'romance', 'mystery'}, "BOOK-abcdef")
        book4 = Book("FakeBook4", "path/to/image", "9780366901180", "FakeAuthor", 100, {'fantasy', 'mystery'}, "BOOK-XXXX")
        lib1 = Library("Fake Library", lib_id = "LIBRARY-abcd", books = [book1, book2, book3, book4])
        lib_dict = {
            "lib_id": "LIBRARY-abcd",
            "lib_name": "Fake Library",
            "books": [
                {
                    "book_id": "BOOK-a1b2c3d4",
                    "title": "BookTitle",
                    "image_path": "path/to/image",
                    "isbn": "9780141439518",
                    "author": "FakeAuthor",
                    "page_count": 100,
                    "genres": ["mystery", "romance"]
                },
                {
                    "book_id": "BOOK-12345",
                    "title": "FakeBook",
                    "image_path": "path/to/image",
                    "isbn": "9780366901180",
                    "author": "FakeAuthor",
                    "page_count": 100,
                    "genres": None
                },
                {
                    "book_id": "BOOK-abcdef",
                    "title": "AnotherFakeBook",
                    "image_path": "path/to/image",
                    "isbn": "9780141439518",
                    "author": "FakeAuthor",
                    "page_count": 100,
                    "genres": ["mystery", "romance"]
                },
                {
                    "book_id": "BOOK-XXXX",
                    "title": "FakeBook4",
                    "image_path": "path/to/image",
                    "isbn": "9780366901180",
                    "author": "FakeAuthor",
                    "page_count": 100,
                    "genres": ["fantasy", "mystery"]
                }
            ]
        }

        self.maxDiff = None
        self.assertEqual(lib1.to_dict(), lib_dict)
        self.assertEqual(str(lib1.to_dict()), str(lib_dict))

    def test_empty_lib(self):
        lib1 = Library("Library Name", "LIBRARY-1234", None)
        empty_lib_dict = {
            "lib_name": "Library Name",
            "lib_id": "LIBRARY-1234",
            "books": None
        }
        self.maxDiff = None
        self.assertEqual(lib1.to_dict(), empty_lib_dict)

if __name__ == "__main__":
    unittest.main()
