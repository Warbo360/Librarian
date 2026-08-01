from PySide6.QtGui import QPixmap
from view_models import MainAppViewModel
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QFrame, QGridLayout, QLabel, QLayoutItem, QMenu, QMenuBar, QScrollArea, QWidget, QApplication, QMainWindow, QHBoxLayout, QVBoxLayout, QListWidget, QListWidgetItem,
    QPushButton, QGroupBox
)

class LibraryPaneWidget(QWidget):
    def __init__(self, view_model: MainAppViewModel):
        super().__init__()
        self.view_model: MainAppViewModel = view_model

        self.layout: QVBoxLayout = QVBoxLayout(self)
        self.listwidget: QListWidget = QListWidget()
        self.layout.addWidget(self.listwidget)
        self.layout.addWidget(QLabel("Your Libraries"))

        self.listwidget.itemClicked.connect(self._on_library_clicked)
        self.view_model.libraries_changed.connect(self.refresh_libraries)

        self.refresh_libraries()

    def refresh_libraries(self) -> None:
        self.listwidget.clear()
        for lib_id in self.view_model.library_manager_libraries: # type: ignore
            library: QListWidgetItem = QListWidgetItem(f" Library Name: {lib_id}")
            library.setData(Qt.ItemDataRole.UserRole, lib_id)
            self.listwidget.addItem(library)

    def _on_library_clicked(self, item: QListWidgetItem) -> None:
        library_id = item.data(Qt.ItemDataRole.UserRole)
        self.view_model.library_selected(library_id)

class BookGridPanelWidget(QWidget):
    def __init__(self, view_model: MainAppViewModel):
        super().__init__()
        self.view_model: MainAppViewModel = view_model
        self.layout: QVBoxLayout = QVBoxLayout(self)
        self.layout.addWidget(QLabel("Books in Selected Library"))

        self.scroll_area: QScrollArea = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        self.grid_container: QWidget = QWidget()
        self.grid_layout: QGridLayout = QGridLayout(self.grid_container)
        self.grid_layout.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)

        self.scroll_area.setWidget(self.grid_container)
        self.layout.addWidget(self.scroll_area)

        self.view_model.active_library_changed.connect(self.refresh_book_grid)

    def refresh_book_grid(self, active_library_id: str) -> None:
        while self.grid_layout.count():
            child_book: QLayoutItem | None = self.grid_layout.takeAt(0)
            if child_book and child_book.widget():
                child_book_widget = child_book.widget()
                if child_book_widget is not None:
                    child_book_widget.deleteLater()
        if not active_library_id:
            return

        book_ids: list[str] = self.view_model.active_library_books # type: ignore
        columns: int = 5
        for index, book_id in enumerate(book_ids):
            row: int = index // columns
            col: int = index % columns
            card: QWidget = QWidget()
            card_layout: QVBoxLayout = QVBoxLayout(card)

            img_label: QLabel = QLabel()
            img_label.setFixedSize(100, 140)
            img_label.setScaledContents(True)
            img_label.setText("Cover")

            verified_path: str = self.view_model.get_book_image_by_id(book_id)
            pixmap: QPixmap = QPixmap(verified_path)

            if not pixmap.isNull:
                img_label.setPixmap(pixmap)
            else:
                img_label.setText("Error Image Could not Load")

            title_caption: QLabel = QLabel(f"ID: {book_id}")
            title_caption.setAlignment(Qt.AlignmentFlag.AlignCenter)

            card_layout.addWidget(img_label)
            card_layout.addWidget(title_caption)

            self.grid_layout.addWidget(card, row, col)

class MainAppWindow(QMainWindow):
    def __init__(self, view_model: MainAppViewModel):
        super().__init__()
        self.view_model = view_model
        self.setWindowTitle("Librarian")
        self.showMaximized()
        self._init_menubar()
        self.library_panel: LibraryPaneWidget = LibraryPaneWidget(view_model)

    def _init_menubar(self) -> None:
        self.menubar: QMenuBar = self.menuBar()
        self.file_menu: QMenu = self.menubar.addMenu("File")
        self.edit_menu: QMenu = self.menubar.addMenu("Edit")
        self.view_mneu: QMenu = self.menubar.addMenu("View")
        self.help_menu: QMenu = self.menubar.addMenu("Help")
        exit_action: QAction = self.file_menu.addAction("Exit", self.close)
        exit_action.setShortcut("Ctrl+Q")




