from .book import Book

class Library:

    def __init__(self, name: str, books: list[Book] | None = None):
        self.name: str = name
        self.books: list[Book] = books if books is not None else []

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
