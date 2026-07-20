from PySide6.QtCore import QObject, Property, Slot, Signal
from src.model import Book, Library, LibManager

class MainAppViewModel(QObject):

    # NOTE: Various Signals I anticipate to be needed in the main app view

    text_changed: Signal = Signal(str)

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

    @Slot(str)
    def handle_book_click(self, book_id: str) -> None:
        self._active_book = book_id
