import sys

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QApplication,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Centered Icons in QListWidget")

        self.list_widget = QListWidget()

        # Switch to icon mode — icons appear above text, centered.
        self.list_widget.setViewMode(QListWidget.ViewMode.IconMode)

        # Set the icon size for the widget.
        self.list_widget.setIconSize(QSize(48, 48))

        # Optional: prevent items from being dragged around.
        self.list_widget.setMovement(QListWidget.Movement.Static)

        # Add some items.
        for label in ["Open", "Save", "Print", "Close"]:
            item = QListWidgetItem(QIcon("test_pics/test.jpg"), label)
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            item.setSizeHint(QSize(80, 80))
            item.setFlags(
                Qt.ItemFlag.ItemIsSelectable | Qt.ItemFlag.ItemIsEnabled
            )
            self.list_widget.addItem(item)

        self.setCentralWidget(self.list_widget)


app = QApplication(sys.argv)
window = MainWindow()
window.resize(400, 200)
window.show()
app.exec()
