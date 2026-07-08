import sys
from PySide6.QtWidgets import QApplication
from mwin import CentralMainWinWidget, MainWindow


def main():

    print("Welcome to Librarian!")

if __name__ == "__main__":

    app = QApplication(sys.argv)
    central_widget: CentralMainWinWidget = CentralMainWinWidget()
    main_window = MainWindow(central_widget)
    main_window.show()
    sys.exit(app.exec())
