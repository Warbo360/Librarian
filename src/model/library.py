from .book import Book
from typing import Any

class Library:

    # NOTE: Books are stored in dicts with book id as the key string to the rest of the book

    def __init__(self, lib_id: str, name: str, books: list[Book] | None = None):
        self.lib_id: str = lib_id
        self.name: str = name
        self.books: dict[str, Book] = {book.book_id: book for book in books} if books else {}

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

    def to_dict(self) -> dict[str, Any]:
        lib_dict: dict = {"lib_id": self.lib_id, "lib_name": self.name}
        lib_dict["books"] = [self.books[book].to_dict() for book in self.books] if self.books else None
        return lib_dict

    @classmethod
    def from_dict(cls, data: dict) -> Library:
        id: str = data["lib_id"]
        name: str = data["lib_name"]
        raw_books: list | None = data.get("books")
        books = [Book.from_dict(book) for book in raw_books] if raw_books else []
        return cls(id, name, books)

    def __str__(self) -> str:
        book_str = "\n".join(f" - {str(book)}" for book in self.books.values())
        return (
            f"\nLibrary ID: {self.lib_id}\n"
            f"Library Name: {self.name}\n"
            f"Books:\n{book_str}"
        )

    def __repr__(self) -> str:
        book_list: list =  list(self.books.values())
        return f"Library(lib_id={self.lib_id!r}, name={self.name!r}, books={book_list!r})"
