from PySide6.QtCore import QObject, Property, Slot, Signal
from src.model import Book, Library, LibManager

class MainAppViewModel(QObject):

    # --- Main App Window Signals: Books ---
    active_book_changed: Signal = Signal(str)
    books_added: Signal = Signal(list[str])
    books_removed: Signal = Signal(list[str])
    books_cleared: Signal = Signal()

    # --- Main App Window Signals: Libraries ---
    active_library_changed: Signal = Signal(str)
    libraries_added: Signal = Signal(list[str])
    libraries_removed: Signal = Signal(list[str])
    libraries_cleared: Signal = Signal()


    def __init__(self, lib_manager: LibManager | None = None):
        super().__init__()
        self._lib_manager: LibManager | None = lib_manager
        self._active_book: Book | None = None
        self._active_library: Library | None = None

    # === Active Book Properties ===
    @Property(str, notify = active_book_changed)
    def active_book_title(self) -> str:
        if self._active_book:
            return self._active_book.title
        return ""

    @Property(str, notify = active_book_changed)
    def active_book_img(self) -> str:
        if self._active_book:
            return self._active_book.image_path
        return ""

    @Property(str, notify = active_book_changed)
    def active_book_isbn(self) -> str:
        if self._active_book:
            return self._active_book.isbn if self._active_book.isbn else ""
        return ""

    @Property(str, notify = active_book_changed)
    def active_book_author(self) -> str:
        if self._active_book:
            return self._active_book.author if self._active_book.author else ""
        return ""


