from PySide6.QtGui import QAction, QPixmap
from src.view_models import MainAppViewModel
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QDialog, QFrame, QGridLayout, QLabel, QLayoutItem, QMenu, QMenuBar, QMessageBox, QScrollArea, QWidget, QMainWindow, QHBoxLayout, QVBoxLayout, QListWidget, QListWidgetItem,
    QPushButton
)
from .book_inspect_dialog import BookInspectorDialog
from .add_book_dialog import AddBookDialog
from .add_library_dialog import AddLibraryDialog

class LibraryPaneWidget(QWidget):
    def __init__(self, view_model: MainAppViewModel):
        super().__init__()
        self.view_model: MainAppViewModel = view_model

        self.layout: QVBoxLayout = QVBoxLayout(self)
        self.listwidget: QListWidget = QListWidget()
        self.layout.addWidget(QLabel("Your Libraries"))
        self.layout.addWidget(self.listwidget)
        self.add_library_button: QPushButton = QPushButton("➕ Add New Library")
        self.remove_library_button: QPushButton = QPushButton("Delete Selected Library")
        self.remove_library_button.setEnabled(False)
        self.layout.addWidget(self.remove_library_button)
        self.layout.addWidget(self.add_library_button)

        self.add_library_button.clicked.connect(self._on_add_library_clicked)
        self.remove_library_button.clicked.connect(self._on_remove_library_clicked)
        self.listwidget.itemClicked.connect(self._on_library_clicked)
        self.view_model.libraries_changed.connect(self.refresh_libraries)

        self.refresh_libraries()

    def refresh_libraries(self) -> None:
        self.listwidget.clear()

        # ================================================================================ #
        # === Enables/Disables the Remove Library Button if there is an active Library === #
        # ================================================================================ #

        has_active_library: bool = bool(self.view_model.active_library_id)
        self.remove_library_button.setEnabled(has_active_library)

        # ================================================================ #
        # === Populates LibraryPaneWidget with ViewModel Library items === #
        # ================================================================ #

        for lib_id in self.view_model.library_manager_libraries: # type: ignore
            library = self.view_model._lib_manager.get_library(lib_id) if self.view_model._lib_manager else None
            library_name = library.name if library else lib_id
            library_name_widget = QListWidgetItem(f"{library_name}")
            library_name_widget.setData(Qt.ItemDataRole.UserRole, lib_id)
            self.listwidget.addItem(library_name_widget)
            if lib_id == self.view_model.active_library_id:
                self.listwidget.setCurrentItem(library_name_widget)

    def _on_library_clicked(self) -> None:
        item = self.listwidget.currentItem()
        is_library_selected = item is not None
        self.remove_library_button.setEnabled(is_library_selected)
        if not is_library_selected:
            return
        library_id = item.data(Qt.ItemDataRole.UserRole)
        self.view_model.library_selected(library_id)

    def _on_add_library_clicked(self):
        dialog: AddLibraryDialog = AddLibraryDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            library_name = dialog.get_library_name()
            self.view_model.new_library_added(
                library_name = library_name,
                library_id = "",
                book_list = []
            )

        if self.view_model._lib_manager:
            self.view_model._lib_manager.save_to_json("libraries.json")

    def _on_remove_library_clicked(self) -> None:
        item = self.listwidget.currentItem()
        if item is not None:
            library_id = item.data(Qt.ItemDataRole.UserRole)
            confirm = QMessageBox.question(
                self, "Confirm Library Removal",
                "Confirm Library Removal?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if confirm == QMessageBox.StandardButton.Yes:
                self.view_model.library_removed(library_id)
                if self.view_model._lib_manager:
                    self.view_model._lib_manager.save_to_json("libraries.json")

class ClickableBookCard(QFrame):
    single_clicked = Signal(str)
    double_clicked = Signal(str)

    def __init__(self, book_id: str, parent = None):
        super().__init__(parent)
        self.book_id = book_id
        self.setFixedSize(120, 210)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setStyleSheet("""
            ClickableBookCard {
                background-color: #fcfcfc;
                border: 1px solid #bbb;
                border-radius: 4px;
            }
            ClickableBookCard:hover {
                background-color: #f0f4f8;
                border: 1px solid #357abd;
            }
        """)

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.single_clicked.emit(self.book_id)

    def mouseDoubleClickEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.double_clicked.emit(self.book_id)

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

        self.add_book_button: QPushButton = QPushButton("➕ Add New Book")
        self.add_book_button.setEnabled(False)
        self.layout.insertWidget(1, self.add_book_button)

        self.view_model.active_library_changed.connect(self.refresh_book_grid)
        self.add_book_button.clicked.connect(self._on_add_book_clicked)

    def refresh_book_grid(self, active_library_id: str) -> None:
        self.current_book_id = None
        self.add_book_button.setEnabled(bool(active_library_id))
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
            card = ClickableBookCard(book_id)
            card_layout: QVBoxLayout = QVBoxLayout(card)
            card_layout.setContentsMargins(5, 5, 5, 5)
            card_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

            img_label: QLabel = QLabel()
            img_label.setFixedSize(100, 140)
            img_label.setScaledContents(True)
            img_label.setStyleSheet("border: 1px solid #bbb; background-color: #f0f0f0;")
            img_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

            verified_path: str = self.view_model.get_book_image_by_id(book_id)
            pixmap: QPixmap = QPixmap(verified_path)

            if not pixmap.isNull():
                img_label.setPixmap(pixmap)
            else:
                img_label.setText("Error Image Could not Load")
                img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            # ============================== #
            # === Trash Button for Books === #
            # ============================== #

            delete_book_button = QPushButton("Delete Book")
            delete_book_button.setFixedSize(90, 24)
            delete_book_button.setStyleSheet("""
                QPushButton { background-color: #ffeef0; color: #cc0000; border; 1px solid #ccaabb; border-radius; 3px; }
                QPushButton:hover { background-color: #ff3344; color: white; border: 1px solid #cc0000; }
            """)

            title_caption: QLabel = QLabel(f"{self.view_model.get_book_title_by_id(book_id)}")
            title_caption.setAlignment(Qt.AlignmentFlag.AlignCenter)
            title_caption.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
            title_caption.setStyleSheet("color: #222222; background: transparent;")

            card_layout.addWidget(img_label)
            card_layout.addWidget(title_caption)
            card_layout.addWidget(delete_book_button)

            card.single_clicked.connect(lambda checked = False, b_id = book_id: self._on_book_clicked(b_id))
            card.double_clicked.connect(lambda checked = False, b_id = book_id: self._on_book_double_clicked(b_id))
            delete_book_button.clicked.connect(lambda checked = False, b_id = book_id: self._on_delete_book_clicked(b_id))

            self.grid_layout.addWidget(card, row, col)

    def _on_book_clicked(self, book_id: str) -> None:
        self.current_book_id = book_id
        self.view_model.book_selected_from_active_library(book_id)

    def _on_book_double_clicked(self, book_id: str) -> None:
        self.view_model.book_selected_from_active_library(book_id)
        BookInspectorDialog(self.view_model, self).exec()

    def _on_book_deselected(self) -> None:
        if self.current_book_id:
            self.view_model.book_deselected_from_active_library(self.current_book_id)
        self.current_book_id = None

    def _on_add_book_clicked(self):
        self.dialog: AddBookDialog = AddBookDialog(self)
        if self.dialog.exec() == QDialog.DialogCode.Accepted:
            data = self.dialog.get_form_data()
            self.view_model.add_book_to_active_library(
                book_title = data["title"],
                book_image = data["image"],
                book_isbn = data["isbn"],
                book_author = data["author"],
                book_page_count = data["pages"],
                book_genres = data["genres"]
            )

    def _on_delete_book_clicked(self, book_id: str) -> None:
        confirm = QMessageBox.question(
            self, "Remove Book",
            f"Confirm Book Deletion",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if confirm == QMessageBox.StandardButton.Yes:
            self.view_model.remove_book_from_active_library(book_id)
            if self.view_model._lib_manager:
                self.view_model._lib_manager.save_to_json("libraries.json")

class MainAppWindow(QMainWindow):
    def __init__(self, view_model: MainAppViewModel):
        super().__init__()
        self.view_model = view_model
        self.setWindowTitle("Librarian")
        self.showMaximized()
        self.library_panel: LibraryPaneWidget = LibraryPaneWidget(self.view_model)
        self.book_panel: BookGridPanelWidget = BookGridPanelWidget(self.view_model)
        self.central_layout: QHBoxLayout = QHBoxLayout()
        self.central_layout.addWidget(self.library_panel, stretch = 1)
        self.central_layout.addWidget(self.book_panel, stretch = 3)
        self.central_widget: QWidget = QWidget()
        self.central_widget.setLayout(self.central_layout)
        self.setCentralWidget(self.central_widget)

        self.menubar: QMenuBar = self.menuBar()
        self.file_menu: QMenu = self.menubar.addMenu("File")

        exit_action: QAction = self.file_menu.addAction("Exit", self.close)
        exit_action.setShortcut("Ctrl+Q")

        # ========================================= #
        # === Edit Menubar Actions and Submenus === #
        # ========================================= #

        self.edit_menu: QMenu = self.menubar.addMenu("Edit")

        add_book_action: QAction = self.edit_menu.addAction("Add Book", self.book_panel._on_add_book_clicked)
        add_book_action.setShortcut("Ctrl+A")

        remove_book_action: QAction = self.edit_menu.addAction(
            "Remove Book",
            self._on_menu_delete_book_triggered
        )
        remove_book_action.setShortcut("Ctrl+D")

        add_library_action: QAction = self.edit_menu.addAction("Add Library", )
        add_library_action.setShortcut("Alt+A")

        remove_library_action: QAction = self.edit_menu.addAction(
            "Remove Library",
            self.library_panel._on_remove_library_clicked
        )
        remove_library_action.setShortcut("Alt+D")

        self.view_mneu: QMenu = self.menubar.addMenu("View")
        self.help_menu: QMenu = self.menubar.addMenu("Help")

    def _on_menu_delete_book_triggered(self):
        active_id = self.book_panel.current_book_id
        if active_id is not None:
            self.book_panel._on_delete_book_clicked(active_id)

