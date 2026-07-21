from .book import Book

class Library:

    def __init__(self, lib_id: str, name: str):
        self.lib_id: str = lib_id
        self.name: str = name
        self.books: dict[str, Book]

    def add_book(self, book: Book) -> None:
        self.books[book.book_id] = book

    def add_books(self, books: list [Book]) -> None:
        for book in books:
            self.add_book(book)

    def get_book(self, book: Book) -> Book | None:
        if self.books[book.book_id]:
            return self.books[book.book_id]
        return None

    def remove_book(self, book: Book) -> Book | None:
        self.books.pop(book.book_id, None)

    def remove_books(self, books: list[Book]) -> list[Book] | None:
        book_list: list[Book] = []
        for book in books:
            if book.book_id in self.books:
                popped_book: Book = self.books.pop(book.book_id)
                book_list.append(popped_book)
        return book_list

    def to_dict(self) -> dict[str, str | list[dict[str, str | None]]]:
        lib_dict: dict = {}
        lib_dict["name"] = self.name
        if self.books:
            lib_dict["books"] = [book.to_dict() for book in self.books]
        else:
            lib_dict["books"] = None
        return lib_dict

    @classmethod
    def from_dict(cls, data: dict) -> Library:
        books_data: list | None = data.get("books")
        if books_data:
            nested_books: list[Book] = [Book.from_dict(book_data) for book_data in books_data]
            return cls(name = data["name"], books = nested_books)
        return cls(name = data["name"], books = None)

    def __str__(self) -> str:
        return_string: str = ""
        return_string = return_string + f"{self.name}:\n"
        if self.books:
            for book in self.books:
                return_string = return_string + f"  - {str(book)}\n"
        return return_string
