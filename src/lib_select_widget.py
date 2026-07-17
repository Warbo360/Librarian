from PySide6.QtCore import Qt
from PySide6.QtGui import QPalette, QColor
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QHBoxLayout, QLabel, QLineEdit, QListWidget, QMainWindow, QMessageBox, QVBoxLayout, QListWidgetItem, QWidget
from book_viewer_widget import BookWidget

# Will be alongside another list widget that holds the books covers and titles
# while this widget will hold a vertical collection of libraries that already
# exist

class LibSelect(QListWidget):
    def __init__(self):
        super().__init__()

        # Selected Library
        self.selectedLibrary: LibraryWidget | None = None
        self.libraryList: list[LibraryWidget | None] = []

        # Frame
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("blue"))
        self.setPalette(palette)

        # Layout of the List Widget
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Dimensions and spacing of items in the widget
        self.setMaximumWidth(200)
        self.setSpacing(5)

        # Signal for clicking on a particular library in the widget
        self.itemClicked.connect(self.on_library_click)

    # Method for adding a library
    def add_library(self, lib_widget: LibraryWidget):
        self.insertItem(self.count() + 1, lib_widget)
        self.libraryList.append(lib_widget)

    # Method for setting currently selected library
    def on_library_click(self, library: LibraryWidget):
        if self.selectedLibrary == library:
            return
        self.currentItem().setSelected(False)
        library.setSelected(True)
        self.setCurrentItem(library)
        self.selectedLibrary = library

    def library_from_dict(self, library: dict[str, str | list[dict[str, str]]]) -> None:
        lib_title: str = library["lib_title"]
        child_library: LibraryWidget = LibraryWidget(lib_title)
        self.add_library(child_library)
        for book in library["children_books"]:
            book_title: str = book["book_title"]
            book_image: str = book["image_path"]
            child_library.add_book(BookWidget(book_title, book_image))


class LibraryWidget(QListWidgetItem):
    def __init__(self, lib_title: str):
        super().__init__()
        self.setText(lib_title)
        self.book_list: list[BookWidget] = []
        self.book_count: int = 0

    def add_book(self, book: BookWidget):
        if self.isSelected():
            self.book_list.append(book)
            print(self.book_list)
            self.book_count += 1

    def to_dict(self) -> dict[str, str | list[dict[str, str]]]:
        children_books: list[dict[str, str]] = []
        for book in self.book_list:
            children_books.append(book.to_dict())
        lib_dict: dict[str, str | list[dict[str, str]]] = {
            "class": "LibraryWidget",
            "lib_title": self.text(),
            "children_books": children_books
        }
        return lib_dict

class AddLibraryDialog(QDialog):
    def __init__(self, parent):
        super().__init__(parent)
        self.setWindowTitle("Add Library")
        self.edit_layout: QHBoxLayout = QHBoxLayout()
        self.edit_label: QLabel = QLabel("Library Name")
        self.edit = QLineEdit("", self)
        self.edit_layout.addWidget(self.edit_label)
        self.edit_layout.addWidget(self.edit)
        self.edit_widget: QWidget = QWidget()
        self.edit_widget.setLayout(self.edit_layout)

        buttons = (
            QDialogButtonBox.StandardButton.Ok |
            QDialogButtonBox.StandardButton.Close
        )
        self.buttonbox: QDialogButtonBox = QDialogButtonBox(buttons)
        self.buttonbox.accepted.connect(self.accept)
        self.buttonbox.rejected.connect(self.reject)

        self.layout: QVBoxLayout = QVBoxLayout()
        self.layout.addWidget(self.edit_widget)
        self.layout.addWidget(self.buttonbox)
        self.setLayout(self.layout)

class NoLibSelectForSaveMessage(QMessageBox):
    def __init__(self, parent: QMainWindow | None = None):
        super().__init__(parent)
        self.setIcon(QMessageBox.Icon.Warning)
        self.setWindowTitle("No Library Selected")
        self.setText("No library selected for save operation")
        self.setStandardButtons(QMessageBox.StandardButton.Close)
        self.setParent(parent)
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint)










