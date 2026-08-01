import os
from PySide6.QtCore import QObject, Property, Slot, Signal
from src.model import Book, Library, LibManager
from pathlib import Path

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
    libraries_changed: Signal = Signal()


    def __init__(self, lib_manager: LibManager | None = None):
        super().__init__()
        self._lib_manager: LibManager | None = lib_manager
        self._active_book: Book | None = None
        self._active_library: Library | None = None

    # === Active Book Properties ===

    @Property(str, notify = active_book_changed)
    def active_book_title(self) -> str:
        return (self._active_book and self._active_book.title) or ""

    @Property(str, notify = active_book_changed)
    def active_book_img(self) -> str:
        return (self._active_book and self._active_book.image_path) or ""

    @Property(str, notify = active_book_changed)
    def active_book_isbn(self) -> str:
        return (self._active_book and self._active_book.isbn) or ""

    @Property(str, notify = active_book_changed)
    def active_book_author(self) -> str:
        return (self._active_book and self._active_book.author) or ""

    @Property(int, notify = active_book_changed)
    def active_book_page_count(self) -> int:
        return (self._active_book and self._active_book.page_count) or 0

    @Property(str, notify = active_book_changed)
    def active_book_page_count_display(self) -> str:
        page_count: int = self.active_book_page_count # type: ignore (thinks its an Property type so it does not like int)
        return f"Page Count: {page_count}" if page_count > 0 else f"Page Count: Unknown"

    @Property(list, notify = active_book_changed)
    def active_book_genres(self) -> list[str]:
        if self._active_book and self._active_book.genres:
            return list(self._active_book.genres)
        return []

    @Property(str, notify = active_book_changed)
    def active_book_genres_display(self) -> str:
        genres_list: list[str] = self.active_book_genres # type: ignore
        if genres_list:
            return f"Genres: {', '.join(genres_list)}"
        return "Genres: Unknown"

    @Property(str, notify = active_book_changed)
    def active_book_id(self) -> str:
        return (self._active_book and self._active_book.book_id) or ""

    # === Active Library Properties ===

    @Property(str, notify = active_library_changed)
    def active_library_id(self) -> str:
        return (self._active_library and self._active_library.lib_id) or ""

    @Property(list, notify = active_library_changed)
    def active_library_books(self) -> list[str]:
        if self._active_library and self._active_library.books:
            return list(self._active_library.books)
        return []

    @Property(str, notify = active_library_changed)
    def active_library_books_display(self) -> str:
        book_list: list[str] = self.active_library_books # type: ignore
        if book_list:
            joined_books: str = '\n - '.join(book_list)
            return f"Book List: {joined_books}"
        return "No Books"

    # === Library Manager Properties ===

    @Property(list, notify = libraries_changed)
    def library_manager_libraries(self) -> list[str]:
        if self._lib_manager and self._lib_manager.libraries:
            return list(self._lib_manager.libraries)
        return []

    @Property(str, notify = libraries_changed)
    def library_manager_libraries_display(self) -> str:
        if self._lib_manager and self._lib_manager.libraries:
            library_list: list = list(self._lib_manager.libraries)
            joined_libs: str = f"\n - ".join(library_list)
            return f"Library List:\n - {joined_libs}"
        return "No Libraries"

    # === Book Slots for ViewModel to Recieve Messages From ===

    @Slot(str, str, str, str, int, object)
    def add_book_to_active_library(
        self,
        book_title: str,
        book_image: str,
        book_isbn: str = "",
        book_author: str = "",
        book_page_count: int = 0,
        book_genres: list[str] | None = None,
        book_id: None = None
    ) -> None:
        if not self._active_library:
            print("Cannot add a book with no library selected")
            return
        genres_set = book_genres if book_genres else []
        genres_set = set(genres_set)
        new_book: Book = Book(book_title, book_image, book_isbn, book_author, book_page_count, genres_set, book_id)
        self._active_library.add_book(new_book)
        if self._lib_manager:
            self._lib_manager.save_to_json("libraries.json")
        self.books_added.emit()
        self.active_library_changed.emit(self.active_library_id)

    @Slot(str)
    def remove_book_from_active_library(self, book_id: str) -> None:
        if not self._active_library:
            print("Cannot remove a book with no library selected")
            return
        if book_id not in self._active_library.books:
            print("Book is not in selected library")
            return
        if book_id == self.active_book_id:
            self._active_book = None
            self.active_book_changed.emit("")
        removed_book: Book = self._active_library.books[book_id]
        self._active_library.remove_book(removed_book)
        self.books_removed.emit()
        self.active_library_changed.emit(self.active_library_id)

    @Slot(str)
    def book_selected_from_active_library(self, book_id: str) -> None:
        if not self._active_library:
            print("No library currently selected")
            return
        if book_id not in self._active_library.books:
            print("Book is not in selected library")
            return
        selected_book: Book = self._active_library.books[book_id]
        self._active_book = selected_book
        self.active_book_changed.emit(selected_book.book_id)

    @Slot(str)
    def book_deselected_from_active_library(self, book_id: str) -> None:
        if not self._active_library:
            print("No active library currently selected")
            return
        if not self._active_book or book_id != self._active_book.book_id:
            print("Deselected book is not the currently active book")
            return
        self._active_book = None
        self.active_book_changed.emit("")

    # === Active Library Slot ===

    @Slot(str, str, list)
    def new_library_added(self, library_name: str, library_id: str, book_list: list) -> None:
        if not self._lib_manager:
            print("No active library manager configured")
            return
        new_library: Library = Library(library_name, library_id, book_list)
        self._active_library = new_library
        self._lib_manager.add_library(new_library)
        self._lib_manager.save_to_json("libraries.json")
        self.libraries_changed.emit()
        self.active_library_changed.emit(new_library.lib_id)

    @Slot(str)
    def library_removed(self, library_id: str) -> None:
        if not self._lib_manager:
            print("No active library manager configured")
            return
        if library_id not in self._lib_manager.libraries:
            print("Library not in current collection")
            return
        self._lib_manager.remove_library(library_id)
        self.libraries_changed.emit()
        self.libraries_removed.emit()

    @Slot(str)
    def library_selected(self, library_id: str) -> None:
        if not self._lib_manager:
            print("No active library manager configured")
            return
        if library_id == self.active_library_id:
            return
        selected_library: Library = self._lib_manager.libraries[library_id]
        self._active_library = selected_library
        self._active_book = None
        self.active_library_changed.emit(library_id)
        self.active_book_changed.emit("")

    @Slot(str)
    def library_deselected(self, library_id: str) -> None:
        if not self._lib_manager:
            print("No active library manager configured")
            return
        if library_id != self.active_library_id:
            return
        self._active_library = None
        self._active_book = None
        self.active_book_changed.emit("")
        self.libraries_changed.emit()

    def get_book_image_by_id(self, book_id: str) -> str:
        root = self.get_project_root()
        default_image: str = str(root / "assets" / "default_book_image.png")
        if not self._active_library or (book_id not in self._active_library.books):
            return default_image
        book_model_image_file_path: str = self._active_library.books[book_id].image_path
        if book_model_image_file_path and os.path.exists(book_model_image_file_path):
            return book_model_image_file_path
        return default_image

    def get_book_title_by_id(self, book_id:str) -> str:
        if not self._active_library:
            return "No active library selected"
        if book_id not in self._active_library.books:
            return "Book is not in selected library"
        book_title: str = self._active_library.books[book_id].title
        return book_title

    def get_project_root(self) -> Path:
        current_path = Path(__file__).resolve()
        for parent in current_path.parents:
            if (parent / "main.py").exists():
                return parent
        return current_path.parent

    def get_library_name_by_id(self, library_id: str) -> str:
        if not self._lib_manager:
            return "No library manager configured currently"
        if library_id not in self._lib_manager.libraries:
            return f"Selected library ID not in current environment"
        library_name: str = self._lib_manager.libraries[library_id].name
        return library_name



















