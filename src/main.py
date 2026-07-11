import sys
from PySide6.QtWidgets import QApplication, QHBoxLayout, QWidget
from mwin import MainWindow
from book_viewer_widget import BookViewer
from lib_select_widget import LibSelect, LibraryWidget


def main():

    print("Welcome to Librarian!")

if __name__ == "__main__":

    app = QApplication(sys.argv)

    center = QWidget()
    layout = QHBoxLayout()

    viewer = BookViewer()
    viewer.resize(200, 200)

    lib = LibSelect()
    lib1 = LibraryWidget("library 1")
    lib2 = LibraryWidget("library 2")
    lib.insertItem(0, lib1)
    lib.insertItem(1, lib2)

    layout.addWidget(viewer)
    layout.addWidget(lib)

    center.setLayout(layout)

    main_window = MainWindow()
    main_window.showMaximized()

    main_window.setCentralWidget(center)

    sys.exit(app.exec())
