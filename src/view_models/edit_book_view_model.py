from PySide6.QtCore import Property, QObject, Signal, Slot
from src.model import Book

# NOTE: View Model for a popup menu for when a given book is double clicked,
# should display the associated data of the book in a user freindly format but
# also allow editing of book information optionally as well

class EditBookViewModel(QObject):

    image_changed: Signal = Signal(str)
    title_changed: Signal = Signal(str)
    author_changed: Signal = Signal(str)
    isbn_changed: Signal = Signal(str)
    open_detail_window_menu: Signal = Signal(dict)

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

    @Property(str, notify = image_changed)
    def image_path(self) -> str:
        return self.book.image_path

    # NOTE: How Slots for the view model should work in general, can add logic
    # that checks for other internal stat (like if we added a submit button)
    # but in general how it should work

    @Slot(str)
    def handle_title_change(self, text: str):
        self.book.title = text


