import sys
from PySide6.QtWidgets import QApplication
from central_widget import CentralDataWidget
from mwin import MainWindow


def main():

    print("Welcome to Librarian!")

if __name__ == "__main__":

    app = QApplication(sys.argv)
    center = CentralDataWidget()
    main_window = MainWindow(center)
    main_window.showMaximized()
    sys.exit(app.exec())
