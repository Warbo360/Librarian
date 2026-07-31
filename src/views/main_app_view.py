from view_models import MainAppViewModel
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QGridLayout, QLabel, QMenuBar, QScrollArea, QWidget, QApplication, QMainWindow, QHBoxLayout, QVBoxLayout, QListWidget, QListWidgetItem,
    QPushButton, QGroupBox
)

class MainAppWindow(QMainWindow):
    def __init__(self, view_model: MainAppViewModel):
        super().__init__()
        self.view_model = view_model
        self.setWindowTitle("Librarian")
        self.showMaximized()
        self._init_ui()
        self._init_menubar()

    def _init_menubar(self) -> None:
        self.menubar: QMenuBar = self.menuBar()
        self.menubar.addMenu("File")
        self.menubar.addMenu("Edit")
        self.menubar.addMenu("View")
        self.menubar.addMenu("Help")

    def _init_ui(self) -> None:

        # === Main App Wrapper ===
        main_app_wrapper_widget: QWidget = QWidget()
        main_app_wrapper_layout: QHBoxLayout = QHBoxLayout()

        # === Right Book Viewer ===
        book_viewer_widget: QWidget = QWidget()
        book_viewer_layout: QVBoxLayout = QVBoxLayout()
        book_scrolling_viewer_sub_widget: QScrollArea = QScrollArea()
        book_viewer_layout.addWidget(book_scrolling_viewer_sub_widget)
        book_viewer_widget.setLayout(book_viewer_layout)

        # === Left Library Selection ===
        library_selection_widget: QWidget = QWidget()
        library_viewer_layout: QVBoxLayout = QVBoxLayout()
        self.library_list_widget: QListWidget = QListWidget()
        library_list_label: QLabel = QLabel("Your Libraries")
        library_viewer_layout.addWidget(library_list_label)
        library_viewer_layout.addWidget(self.library_list_widget)
        library_selection_widget.setLayout(library_viewer_layout)

        # === Linking the Separate Sections to Main Wrapper ===
        main_app_wrapper_layout.addWidget(library_selection_widget)
        main_app_wrapper_layout.addWidget(book_viewer_widget)
        main_app_wrapper_widget.setLayout(main_app_wrapper_layout)
        self.setCentralWidget(main_app_wrapper_widget)


