
class Book:

    def __init__(self, title: str, image_path: str, isbn: str | None = None, author: str | None = None):
        self.title: str = title
        self.author: str | None = author
        self.image_path: str = image_path
        self.isbn: str | None = isbn

    def __str__(self) -> str:
        return f"{self.title}: {self.image_path}, {self.isbn}, {self.author}"
