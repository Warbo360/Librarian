import sys
from PySide6.QtWidgets import QApplication, QGraphicsScene
from cwidget import CentralContainerWidget
from mwin import MainWindow


def main():

    print("Welcome to Librarian!")

if __name__ == "__main__":

    app = QApplication(sys.argv)
    center = CentralContainerWidget(
        QGraphicsScene(),
        "This is some text that goes here"
    )
    main_window = MainWindow(center)
    main_window.showMaximized()
    sys.exit(app.exec())
