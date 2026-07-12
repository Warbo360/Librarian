from PySide6.QtGui import QColor, QIcon, QPalette
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QGridLayout, QListWidget, QListWidgetItem

class BookViewer(QListWidget):
    def __init__(self):
        super().__init__()
        self.setAutoFillBackground(True)

        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("blue"))
        self.setPalette(palette)

        layout = QGridLayout()
        self.setLayout(layout)

    def add_book(self, book_item: QListWidgetItem):
        pass

class BookWidget(QListWidgetItem):
    def __init__(self, book_title: str, image_path: str):
        super().__init__()
        self.setIcon(QIcon(image_path))
        self.setText(book_title)
