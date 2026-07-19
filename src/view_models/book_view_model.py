from PySide6.QtCore import Property, QObject, Signal, Slot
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

    @Property(str, notify = title_changed)
    def title(self) -> str:
        return self.book.title

    @Property(str, notify = author_changed)
    def author(self) -> str:
        if self.book.author:
            return self.book.author
        return "N/A"

    @Property(str, notify = isbn_changed)
    def isbn(self) -> str:
        if self.book.isbn:
            return self.book.isbn
        return "N/A"

    @Property(QPixmap, notify = image_changed)
    def image(self) -> QPixmap:
        return QPixmap(self.book.image_path)

    @Slot()
    def handle_title_change(self):
        pass
