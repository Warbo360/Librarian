from PySide6.QtGui import QPalette, QColor
from PySide6.QtWidgets import QDialog, QLineEdit, QListWidget, QPushButton, QVBoxLayout, QListWidgetItem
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

        self.itemClicked.connect(self.on_library_click)

    def add_library(self, lib_widget: LibraryWidget):
        self.insertItem(self.count() + 1, lib_widget)

    def on_library_click(self, library: LibraryWidget):
        self.currentItem().setSelected(False)
        library.setSelected(True)
        self.setCurrentItem(library)

class LibraryWidget(QListWidgetItem):
    def __init__(self, lib_title: str):
        super().__init__()
        self.setText(lib_title)
        self.book_list: list[BookWidget] = []

class AddLibraryDialog(QDialog):
    def __init__(self, parent = None):
        super(AddLibraryDialog, self).__init__(parent)
        self.setWindowTitle("Add Library")
        self.layout: QVBoxLayout = QVBoxLayout()
        self.edit: QLineEdit = QLineEdit("Library Name:")
        self.add: QPushButton = QPushButton("Add")
        self.cancel: QPushButton = QPushButton("Cancel")
        self.layout.addWidget(self.edit)
        self.layout.addWidget(self.add)
        self.layout.addWidget(self.cancel)
        self.setLayout(self.layout)
        self.cancel.clicked.connect(self.close_dialog)

    def show_dialog(self):
        self.exec()

    def close_dialog(self):
        self.close()
