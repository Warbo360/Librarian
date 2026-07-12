from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QIcon, QPalette
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QListView, QListWidget, QListWidgetItem

class BookViewer(QListWidget):
    def __init__(self):
        super().__init__()
        self.setAutoFillBackground(True)

        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("blue"))
        self.setPalette(palette)

        self.ViewMode(QListView.ViewMode.IconMode)
        self.setFlow(QListView.Flow.LeftToRight)
        self.ResizeMode(QListView.ResizeMode.Adjust)
        self.setWrapping(True)
        self.setMovement(QListView.Movement.Static)

    def add_book(self, book_item: QListWidgetItem):
        pass

class BookWidget(QListWidgetItem):
    def __init__(self, book_title: str, image_path: str):
        super().__init__()
        self.setIcon(QIcon(image_path))
        self.setText(book_title)
        self.setSizeHint(QSize(100, 100))
        self.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
