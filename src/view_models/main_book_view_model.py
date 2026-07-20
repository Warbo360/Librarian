from PySide6.QtCore import QObject, Property, Slot, Signal
from src.model import Book, Library, LibManager

class MainAppViewModel(QObject):

    # NOTE: Various Signals I anticipate to be needed in the main app view

    active_book_changed: Signal = Signal(str)
    active_library_changed: Signal = Signal(str)
    open_edit_book_dialog: Signal = Signal(str)


    # NOTE: Takes a lib manager which is the overall wrapper for all libraries
    # that would make the app persistent across sessions, could in thoery add
    # on to that model for profile configurations across different users but a
    # future nice-to-have

    def __init__(self, lib_manager: LibManager):
        super().__init__()
        self._lib_manager: LibManager = lib_manager

        # NOTE: On app loading no library or book are selected thus the initial
        # properties are none, but would get updated as items are selected in app

        self._active_library: str | None = None
        self._active_book: str | None = None
        self._active_drop_element: str | None = None

    @Property(object, notify = active_book_changed)
    def active_book(self) -> Book | None:
        if self._active_library and self._active_book:
            library: Library | None = self._lib_manager.get_library(self._active_library)
            if not library:
                return None
            for book in library.books:
                if book.title == self._active_book:
                    return book
        return None

    @Slot(str)
    def handle_book_click(self, book_title: str) -> None:
        self._active_book = book_title

    @Slot(str)
    def edit_book(self, book_title: str) -> None:
        self._active_book = book_title
        self.open_edit_book_dialog.emit(book_title)

    @Slot(str)
    def handle_library_change(self, library_name: str) -> None:
        self._active_library = library_name
        self.active_library_changed.emit(library_name)

    @Slot(str)
    def handle_library_click(self, library_name: str) -> None:
        self._active_library = library_name
