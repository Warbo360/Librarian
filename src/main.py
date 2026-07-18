from model import Book, Library, CustomEncoder, custom_decoder
import json

def main():

    book1 = Book("Book 1", "test/path/here", None, None)
    book2 = Book("Book 2", "test/path/here", None, None)

    library1 = Library("Walter's Library", [book1, book2])
    with open("test_save.json", "w") as file:
        json.dump(library1, file, cls = CustomEncoder, indent = 4)
    with open("test_save.json", "r") as file:
        library = json.load(file, object_hook = custom_decoder)
    print(library)


if __name__ == "__main__":
    main()
