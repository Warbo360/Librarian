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
            self.book_id: str = book_id if book_id else f"BOOK-{uuid.uuid4().hex[:8]}"
            self.title: str = title
            self.author: str | None = author
            self.image_path: str = image_path
            self.isbn: str | None = isbn
            self.page_count: int | None = page_count
            self.genres: set[str] | None = {s.lower() for s in genres} if genres else set()

    def __str__(self) -> str:
        return (
            f"Book ID: {self.book_id}, "
            f"Title: {self.title}, "
            f"Author: {self.author}, "
            f"ISBN: {self.isbn}, "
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
            "genres": list(self.genres) if self.genres else None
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
