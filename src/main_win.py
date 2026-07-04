import sys
from PySide6.QtWidgets import QMainWindow, QApplication

from side_bar import SideBar
from main_view import MainView

class MainWindow(QMainWindow):
    def __init__(self, main_view):
        super().__init__()
        self.setWindowTitle("PyLib")

        # Menu
        self.menu = self.menuBar()
        self.file_menu = self.menu.addMenu("File")

        # Exit QAction
        exit_action = self.file_menu.addAction("Exit", self.close)

        self.setCentralWidget(main_view)


def main_window():
    application = QApplication([])

    main_view = MainView()
    side_bar = SideBar()

    window = MainWindow(main_view)
    window.resize(800, 600)
    window.show()

    sys.exit(application.exec())
