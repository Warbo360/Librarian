from PySide6.QtGui import QColor, QPalette
from PySide6.QtGui import QBrush
from PySide6.QtWidgets import QGraphicsView, QGridLayout

class BookViewer(QGraphicsView):
    def __init__(self):
        super().__init__()
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("red"))
        self.setPalette(palette)
        layout = QGridLayout()
        self.setLayout(layout)
        test_color = QColor(QColor(255, 0, 0, 127))
        test_brush = QBrush(test_color)
        self.setBackgroundBrush(test_brush)


