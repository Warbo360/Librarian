from PySide6.QtCore import QObject, Signal
from PySide6.QtGui import QPixmap
from src.model import Book

class BookViewModel(QObject):

    image_changed: Signal = Signal(QPixmap)
    title_changed: Signal = Signal(str)
    author_changed: Signal = Signal(str)
    isbn_changed: Signal = Signal(str)

    def __init__(self, book_model: Book):
        super().__init__()
        self.book: Book = book_model

    @property
    def title(self) -> str:
        return self.book.title

    @property
    def author(self) ->str | None:
        return self.book.author
