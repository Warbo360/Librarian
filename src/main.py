import sys
from PySide6.QtWidgets import QApplication
from model import Book, Library, LibManager
from view_models import MainAppViewModel
from views import MainAppWindow


def main():

    app = QApplication(sys.argv)
    book1: Book = Book("Test Book1", "path/to/image", None, "Fake Author", 100, {'romance', 'history'})
    lib1: Library = Library("Test Library", None, [book1])
    lib_man1: LibManager = LibManager([lib1])
    main_view_model = MainAppViewModel(lib_man1)
    main_window = MainAppWindow(main_view_model)
    main_window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
