from PySide6.QtCore import Slot
from PySide6.QtGui import QPalette, QColor
from PySide6.QtWidgets import QListWidget, QVBoxLayout, QListWidgetItem
from book_viewer_widget import BookWidget

# Will be alongside a viewgraphic widget that holds the books covers
# while this widget will hold a vertical collection of libraries that already
# exist

# Need to re-size so its takes up maybe 1/8 of the verical right side of the
# screen but can be re-sized by the user

class LibSelect(QListWidget):
    def __init__(self):
        super().__init__()
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("blue"))
        self.setPalette(palette)

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.setMaximumWidth(200)
        self.setSpacing(5)

    def add_library(self, lib_widget: LibraryWidget):
        self.insertItem(self.count() + 1, lib_widget)


class LibraryWidget(QListWidgetItem):
    def __init__(self, lib_title: str):
        super().__init__()
        self.setText(lib_title)
        self.book_list: list[BookWidget] = []
        self.curr_selected: bool = False

    @Slot()
    def add_book(self, book_widget: BookWidget):
        if self.isSelected():
            self.book_list.append(book_widget)
