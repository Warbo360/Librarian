from model import Book, Library, LibManager


def main():

    book1: Book = Book("book1", "path/to/image", None, None)
    book2: Book = Book("book2", "path/to/image", "123", "Fake Author Here")
    lib1: Library = Library("lib1", [book1, book2])
    lib_man: LibManager = LibManager()
    lib_man.add_libraries([lib1, lib1])
    lib_man.save_to_json("test_save.json")
    new_lib_man = lib_man.load_from_json("test_save.json")
    print(new_lib_man)
    new_lib_man.save_to_json("test_save2.json")
    empty_lib_man: LibManager = LibManager()
    print(lib_man, empty_lib_man, new_lib_man, sep = "")

if __name__ == "__main__":
    main()
