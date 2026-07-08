import sys
from PySide6.QtWidgets import QApplication
from mwin import MainWindow


def main():

    print("Welcome to Librarian!")

if __name__ == "__main__":

    app = QApplication(sys.argv)
    main_window = MainWindow()
    # main_window.resize(800, 600)
    main_window.showMaximized()
    sys.exit(app.exec())
