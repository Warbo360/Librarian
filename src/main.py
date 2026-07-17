import sys
from PySide6.QtWidgets import QApplication
from main_window import MainWindow


def main():

    print("Welcome to Librarian!")

if __name__ == "__main__":

    app = QApplication(sys.argv)

    main_window = MainWindow()
    main_window.showMaximized()
    main_window.load_libraries()

    sys.exit(app.exec())
