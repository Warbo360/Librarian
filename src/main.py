from model import Book, Library, LibManager


def main():

    book1: Book = Book("Book Title", "path/to/image", "9780141439518", "Fake Author", 100, {'romance', 'mystery'})
    lib1: Library = Library("LIBRARY-123123", "Walter's Library", [book1])
    print(str(lib1))
    print(repr(lib1))

if __name__ == "__main__":
    main()
