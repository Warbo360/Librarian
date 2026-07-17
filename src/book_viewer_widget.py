from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QIcon, QPalette
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QDialog, QHBoxLayout, QListWidget, QListWidgetItem, QLabel, QLineEdit,
    QDialogButtonBox, QMessageBox, QWidget, QVBoxLayout
)


class BookViewer(QListWidget):
    def __init__(self):
        super().__init__()
        self.setAutoFillBackground(True)

        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("blue"))
        self.setPalette(palette)

        self.setViewMode(QListWidget.ViewMode.IconMode)
        self.setFlow(QListWidget.Flow.LeftToRight)
        self.setResizeMode(QListWidget.ResizeMode.Adjust)
        self.setMovement(QListWidget.Movement.Static)
        self.setWrapping(True)
        self.setUniformItemSizes(True)
        self.setWordWrap(True)
        self.setIconSize(QSize(100, 130))
        self.setSpacing(50)
        self.books: list[BookWidget | None] = []

    def add_book(self, book_item: BookWidget):
        self.addItem(book_item)
        self.books.append(book_item)

    def remove_book(self, book_item: BookWidget):
        self.removeItemWidget(book_item)
        self.books.remove(book_item)

    def remove_all_books(self):
        for book in self.books:
            self.remove_book(book)

    def add_books(self, book_list: list[BookWidget]):
        for book in book_list:
            self.add_book(book)

class BookWidget(QListWidgetItem):
    def __init__(
        self,
        book_title: str,
        image_path: str,
    ):
        super().__init__()
        self.setIcon(QIcon(image_path))
        self.setText(book_title)
        self.setTextAlignment(
            Qt.AlignmentFlag.AlignBottom |
            Qt.AlignmentFlag.AlignCenter
        )
        self.image_path = image_path

    def to_dict(self) -> dict[str, str]:
        book_dict: dict[str, str] = {
            "class": "BookWidget",
            "book_title": self.text(),
            "image_path": self.image_path,
        }
        return book_dict

class AddBookDialog(QDialog):
    def __init__(self, parent):
        super().__init__(parent)
        self.setWindowTitle("Add Book")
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

class NoLibSelectForBookMessage(QMessageBox):
    def __init__(self):
        super().__init__()
        self.setIcon(QMessageBox.Icon.Warning)
        self.setWindowTitle("No Selected Library")
        self.setText("Cannot add a book with no selected library")
        self.setStandardButtons(QMessageBox.StandardButton.Close)
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint)
