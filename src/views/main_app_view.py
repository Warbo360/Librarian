import sys
from view_models import MainAppViewModel
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QWidget, QApplication, QMainWindow, QHBoxLayout, QVBoxLayout, QListWidget, QListWidgetItem, Qlabel, QPushButton,
    QGroupBox
)

class MainAppWindow(QMainWindow):
    def __init__(self, view_model: MainAppViewModel):
        super().__init__()
        self.view_model = view_model
        self.setWindowTitle("Librarian")
        self.showMaximized()
        self._init_ui()

    def _init_ui(self) -> None:
        main_book_viewer: QHBoxLayout = QHBoxLayout()
