from PySide6.QtCore import QObject, Property, Slot, Signal
from src.model import Book, Library, LibManager

class MainAppViewModel(QObject):

    # --- Book Lifecycle Events ---
    book_moved: Signal = Signal(str)
    book_added: Signal = Signal(str)
    book_deleted: Signal = Signal(str)
    book_copied: Signal = Signal(str)
    book_edit_opened: Signal = Signal(str)

    # --- Library Lifecycle Events ---
    library_added: Signal = Signal(str)
    library_deleted: Signal = Signal(str)
    library_moved: Signal = Signal(str)
    library_copied: Signal = Signal(str)

    # --- UI Focus Events ---
    active_book_changed: Signal = Signal(str)
    active_library_changed: Signal = Signal(str)

    def __init__(self, lib_manager: LibManager):
        super().__init__()
        self._lib_manager: LibManager = lib_manager
        self._active_library: str | None = None
        self._active_book: str | None = None
        self._copied_temp_book: str | None = None
        self._temp_add_book: str | None = None
