import json
from .book import Book

class Library:

    def __init__(self, name: str, books: list[Book] = []):
        self.name: str = name
        self.books: list[Book] = books

    def to_json(self) -> None:
        with open("test_save.json", "w") as file:
            json.dump(self.__dict__, file)

    def from_json(self) -> object:
        with open("test_save.json", "r") as file:
            libraries: object = json.load(file)
        return libraries

    def __str__(self) -> str:
        return_string: str = ""
        return_string = return_string + f"{self.name}:\n"
        for book in self.books:
            return_string = return_string + f"  - {book}\n"
        return return_string
