from model import Book, Library, LibManager


def main():

    book1: Book = Book("Book Title", "path/to/image", "9780141439518", "Fake Author", 100, {'romance', 'mystery'}, "BOOK-123")
    book2: Book = Book("Book Title", "path/to/image", "9780141439518", "Fake Author", 100, {'romance', 'mystery'}, "BOOK-456")
    book3: Book = Book("Book Title", "path/to/image", "9780141439518", "Fake Author", 100, {'romance', 'mystery'}, "BOOK-789")
    book4: Book = Book("Book Title", "path/to/image", "9780141439518", "Fake Author", 100, {'romance', 'mystery'}, "BOOK-XXX")
    lib1: Library = Library("Walter's Library", "LIBRARY-123", [book1, book2, book3, book4])
    lib2: Library = Library("Leah's Library", "LIBRARY-456", [book1, book2, book3, book4])
    lib3: Library = Library("Leah's Library", "LIBRARY-789")
    libman: LibManager = LibManager([lib1, lib2, lib3])
    empty_libman: LibManager = LibManager()
    print(libman)
    print(empty_libman)
    print(repr(libman))
    print(repr(empty_libman))

if __name__ == "__main__":
    main()
