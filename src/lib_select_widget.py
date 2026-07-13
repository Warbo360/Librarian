from PySide6.QtGui import QPalette, QColor
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QLineEdit, QListWidget, QPushButton, QTextEdit, QVBoxLayout, QListWidgetItem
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
        super().__init__(parent)
        self.setWindowTitle("Add Library")
        buttons = (
            QDialogButtonBox.StandardButton.Ok |
            QDialogButtonBox.StandardButton.Close
        )
        self.buttonbox: QDialogButtonBox = QDialogButtonBox(buttons)
        self.buttonbox.accepted.connect(self.accept)
        self.buttonbox.rejected.connect(self.rejected)
        self.edit = QTextEdit("", documentTitle = "Library Name")
        self.layout: QVBoxLayout = QVBoxLayout()
        self.layout.addWidget(self.edit)
        self.layout.addWidget(self.buttonbox)
        self.setLayout(self.layout)

    def show_dialog(self):
        self.exec()

    def close_dialog(self):
        self.close()
