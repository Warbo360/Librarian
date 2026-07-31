from view_models import MainAppViewModel
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QGridLayout, QLabel, QMenuBar, QScrollArea, QWidget, QApplication, QMainWindow, QHBoxLayout, QVBoxLayout, QListWidget, QListWidgetItem,
    QPushButton, QGroupBox
)

class LibraryPaneWidget(QWidget):
    def __init__(self, view_model: MainAppViewModel):
        super().__init__()
        self.view_model: MainAppViewModel = view_model

        self.layout: QVBoxLayout = QVBoxLayout()
        self.listwidget: QListWidget = QListWidget()
        self.layout.addWidget(self.listwidget)

        self.listwidget.itemClicked.connect(self._on_library_clicked)

    def refresh_libraries(self) -> None:
        self.listwidget.clear()
        for lib_id in self.view_model.library_manager_libraries:
            library: QListWidgetItem = QListWidgetItem(f" Library Name: {lib_id}")
            library.setData(Qt.ItemDataRole.UserRole, lib_id)

    def _on_library_clicked(self, item: QListWidgetItem) -> None:
        library_id = item.data(Qt.ItemDataRole.UserRole)
        self.view_model.library_selected(library_id)

class MainAppWindow(QMainWindow):
    def __init__(self, view_model: MainAppViewModel):
        super().__init__()
        self.view_model = view_model
        self.setWindowTitle("Librarian")
        self.showMaximized()
        self._init_menubar()

    def _init_menubar(self) -> None:
        self.menubar: QMenuBar = self.menuBar()
        self.menubar.addMenu("File")
        self.menubar.addMenu("Edit")
        self.menubar.addMenu("View")
        self.menubar.addMenu("Help")




