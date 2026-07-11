from PySide6.QtCore import QSize
from PySide6.QtGui import QPalette, QColor
from PySide6.QtWidgets import QListView, QVBoxLayout

# Will be alongside a viewgraphic widget that holds the books covers
# while this widget will hold a vertical collection of libraries that already
# exist

# Need to re-size so its takes up maybe 1/8 of the verical right side of the
# screen but can be re-sized by the user

class LibSelect(QListView):
    def __init__(self):
        super().__init__()
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("blue"))
        self.setPalette(palette)

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.setMaximumWidth(200)
