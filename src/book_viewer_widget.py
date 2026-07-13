from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QIcon, QPalette
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QListWidget, QListWidgetItem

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

    def add_book(self, book_item: BookWidget):
        self.addItem(book_item)

class BookWidget(QListWidgetItem):
    def __init__(self, book_title: str, image_path: str):
        super().__init__()
        self.setIcon(QIcon(image_path))
        self.setText(book_title)
        self.setTextAlignment(Qt.AlignmentFlag.AlignBottom |
                              Qt.AlignmentFlag.AlignCenter)
