from model import Book, Library, LibManager


def main():

    book1: Book = Book("BOOK-123", "BOOK TITLE", "path/to/image", "123123", "Fake Author", 100, {"romance", "mystery"})
    book2: Book = Book("BOOK-456", "BOOK TITLE", "path/to/image", "123123", "Fake Author", 100, {"romance", "mystery"})
    lib1: Library = Library("LIBRARY-123123", "Walter's Library", [book1, book2])
    print(str(book1))
    print(str(lib1))
    print(repr(lib1))

if __name__ == "__main__":
    main()
