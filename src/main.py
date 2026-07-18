from model import Book, Library
import json

def main():

    book1 = Book("Book 1", "test/path/here", None, None)
    book2 = Book("Book 2", "test/path/here", None, None)
    library1 = Library("test_library", [book1, book2])
    with open("test_save.json", "w") as file:
        json.dump(library1.to_dict(), file)
    with open("test_save.json", "r") as file:
        reloaded_lib = json.load(file)
    print(print(library1) == print(reloaded_lib))



if __name__ == "__main__":
    main()
