import sys
from view_models import MainAppViewModel
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QGridLayout, QWidget, QApplication, QMainWindow, QHBoxLayout, QVBoxLayout, QListWidget, QListWidgetItem, Qlabel, QPushButton,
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

        # === Main App Wrapper ===
        main_app_wrapper_widget: QHBoxLayout = QHBoxLayout()

        # === Right Book Viewer ===
        main_book_viewer: QGridLayout = QGridLayout()

        # === Left Library Selection ===
        library_viewer: QVBoxLayout = QVBoxLayout()
        library_list: QListWidget = QListWidget()

