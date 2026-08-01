import uuid

class Book:

    def __init__(
        self,
        title: str,
        image_path: str,
        isbn: str | None = None,
        author: str | None = None,
        page_count: int | None = None,
        genres: set[str] | None = None,
        book_id: str | None = None
    ) -> None:

            if isbn is not None:
                if not self.valid_10isbn(isbn) and not self.valid_13isbn(isbn):
                    raise ValueError(f"Invalid ISBN format or chechsum: '{isbn}'")

            self.book_id: str = book_id if book_id else f"BOOK-{uuid.uuid4().hex[:8]}"
            self.title: str = title
            self.author: str | None = author
            self.image_path: str = image_path
            self.isbn: str | None = isbn
            self.page_count: int | None = page_count
            if genres is not None:
                self.genres = {str(s).lower() for s in genres if not isinstance(s, type)}
            else:
                self.genres = set()

    def __str__(self) -> str:
        isbn_str: str | None = ""
        if self.isbn:
            if len(self.isbn) == 10:
                isbn_str = f"{self.isbn[0]}-{self.isbn[1:4]}-{self.isbn[4:9]}-{self.isbn[9]}"
            if len(self.isbn) == 13:
                isbn_str = f"{self.isbn[0:3]}-{self.isbn[3]}-{self.isbn[4:7]}-{self.isbn[7:12]}-{self.isbn[12]}"
        else:
            isbn_str = None
        return (
            f"Book ID: {self.book_id}, "
            f"Title: {self.title}, "
            f"Author: {self.author}, "
            f"ISBN: {isbn_str}, "
            f"Page Count: {self.page_count}, "
            f"Genres: {sorted(self.genres) if self.genres else None}, "
            f"Image File: {self.image_path}"
        )

    def __repr__(self) -> str:
        genre_list: list[str] | None = sorted(self.genres) if self.genres else None
        return (
            f"{type(self).__name__}("
            f"book_id={self.book_id!r}, "
            f"title={self.title!r}, "
            f"author={self.author!r}, "
            f"isbn={self.isbn!r}, "
            f"page_count={self.page_count!r}, "
            f"genres={genre_list!r})"
        )

    def to_dict(self) -> dict[str, str | list[str] | int | None]:
        return {
            "book_id": self.book_id,
            "title": self.title,
            "image_path": self.image_path,
            "isbn": self.isbn,
            "author": self.author,
            "page_count": self.page_count,
            "genres": sorted(self.genres) if self.genres else None
        }

    @classmethod
    def from_dict(cls, data: dict) -> Book:
        return cls(
            book_id = data["book_id"],
            title = data["title"],
            image_path = data["image_path"],
            isbn = data["isbn"],
            author = data["author"],
            page_count = data["page_count"],
            genres = set(data["genres"]) if data.get("genres") is not None else set()
        )

    @staticmethod
    def valid_10isbn(isbn: str) -> bool:

        if len(isbn) != 10:
            return False
        if not isbn[0:9].isnumeric() and not (isbn[-1].lower() == "x" or isbn[-1].lower().isnumeric()):
            return False
        isbn10_sum = 10 if isbn[-1].lower() == "x" else int(isbn[-1])
        for i in range(9):
            isbn10_sum += (int(isbn[i]) * (10 - i))
        return isbn10_sum % 11 == 0

    @staticmethod
    def valid_13isbn(isbn: str) -> bool:
        if len(isbn) != 13:
            return False
        if not isbn.isnumeric():
            return False
        isbn13_sum: int = 0
        for i in range(13):
            if i % 2 == 0:
                isbn13_sum += int(isbn[i])
            else:
                isbn13_sum += (int(isbn[i]) * 3)
        return isbn13_sum % 10 == 0
