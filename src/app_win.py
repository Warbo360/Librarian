import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QLabel

def main_app():
    app = QApplication(sys.argv)
    label = QLabel("Hello World!")
    label.setAlignment(Qt.AlignCenter)
    label.show()
    _ = app.exec()
