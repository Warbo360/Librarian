from .book import Book

class Library:

    def __init__(self, name: str, books: list[Book] = []):
        self.name: str = name
        self.books: list[Book] = books

    def to_dict(self) -> dict[str, str | list[dict[str, str | None]]]:
        return {
            "name": self.name,
            "books": [book.to_dict() for book in self.books]
        }

    @classmethod
    def from_dict(cls, data):
        nested_books = [Book.from_dict(book_data) for book_data in data["books"]]
        return cls(name = data["name"], books = nested_books)

    def __str__(self) -> str:
        return_string: str = ""
        return_string = return_string + f"{self.name}:\n"
        for book in self.books:
            return_string = return_string + f"  - {book}\n"
        return return_string
