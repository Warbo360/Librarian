import sys
from PySide6.QtWidgets import QApplication
from model import Book, Library, LibManager
from view_models import MainAppViewModel
from views import MainAppWindow


def main():

    app = QApplication(sys.argv)
    main_view_model = MainAppViewModel()
    main_window = MainAppWindow(main_view_model)
    main_window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
