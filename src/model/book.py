
class Book:

    def __init__(
        self,
        title: str,
        image_path: str,
        isbn: str | None = None,
        author: str | None = None
    ) -> None:
            self.title: str = title
            self.author: str | None = author
            self.image_path: str = image_path
            self.isbn: str | None = isbn

    def __str__(self) -> str:
        return f"{self.title}: {self.image_path}, {self.isbn}, {self.author}"

    def to_dict(self) -> dict[str, str | None]:
        return {
            "title": self.title,
            "image_path": self.image_path,
            "isbn": self.isbn,
            "author": self.author
        }

    @classmethod
    def from_dict(cls, data: dict) -> Book:
        return cls(
            title = data["title"],
            image_path = data["image_path"],
            isbn = data["isbn"],
            author = data["author"]
        )
