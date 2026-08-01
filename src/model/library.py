from .book import Book
from typing import Any
import uuid

class Library:

    def __init__(self, name: str, lib_id: str | None = None, books: list[Book] | None = None):
        self.name: str = name
        self.lib_id: str = lib_id if lib_id else f"LIBRARY-{uuid.uuid4().hex[:8]}"
        self.books: dict[str, Book] = {book.book_id: book for book in books} if books else {}

    def add_book(self, book: Book) -> None:
        self.books[book.book_id] = book

    def add_books(self, books: list [Book]) -> None:
        for book in books:
            self.add_book(book)

    def get_book(self, book_id: str) -> Book | None:
        return self.books.get(book.book_id)

    def get_books(self, books: list[str]) -> list[Book]:
        book_list: list[Book] = []
        for book in books:
            if book.book_id in self.books:
                current_book = self.get_book(book)
                if current_book:
                    book_list.append(current_book)
        return book_list

    def get_all_books(self) -> list[Book]:
        return list(self.books.values()) if self.books else []

    def remove_book(self, book: Book) -> Book | None:
        return self.books.pop(book.book_id, None)

    def remove_books(self, books: list[Book]) -> list[Book]:
        book_list: list[Book] = []
        for book in books:
            if book.book_id in self.books:
                popped_book: Book = self.books.pop(book.book_id)
                book_list.append(popped_book)
        return book_list

    def remove_all_books(self) -> list[Book]:
        book_list: list[Book] = list(self.books.values()) if self.books else []
        self.books.clear()
        return book_list

    def to_dict(self) -> dict[str, Any]:
        lib_dict: dict = {"lib_id": self.lib_id, "lib_name": self.name}
        lib_dict["books"] = [book.to_dict() for book in self.books.values()] if self.books else None
        return lib_dict

    @classmethod
    def from_dict(cls, data: dict) -> Library:
        name: str = data["lib_name"]
        id: str = data["lib_id"]
        raw_books: list | None = data.get("books")
        books = [Book.from_dict(book) for book in raw_books] if raw_books else []
        return cls(name, id, books)

    def __str__(self) -> str:
        book_str = "\n".join(f" - {str(book)}" for book in self.books.values()) if self.books else " - None"
        return (
            f"\nLibrary ID: {self.lib_id}\n"
            f"Library Name: {self.name}\n"
            f"Books:\n{book_str}"
        )

    def __repr__(self) -> str:
        book_list: list =  list(self.books.values())
        return f"Library(lib_id={self.lib_id!r}, name={self.name!r}, books={book_list!r})"
