import sys
from PySide6.QtWidgets import QApplication, QHBoxLayout, QWidget
from mwin import MainWindow
from book_viewer_widget import BookViewer
from lib_select_widget import LibSelect


def main():

    print("Welcome to Librarian!")

if __name__ == "__main__":

    app = QApplication(sys.argv)

    center = QWidget()
    layout = QHBoxLayout()
    viewer = BookViewer()
    viewer.resize(200, 200)
    lib = LibSelect()
    layout.addWidget(viewer)
    layout.addWidget(lib)

    center.setLayout(layout)

    main_window = MainWindow()
    main_window.showMaximized()

    main_window.setCentralWidget(center)

    sys.exit(app.exec())
