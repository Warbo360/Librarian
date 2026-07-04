from __future__ import annotations
from PySide6.QtWidgets import (QHBoxLayout, QHeaderView, QTableWidget,
                               QTableWidgetItem, QWidget)


class MainView(QWidget):
    def __init__(self):
        super().__init__()
        self.items: int = 0

        self.data: dict[str, str] = {
            "Book 1": "The Chronicles of Narnia",
            "Book 2": "The Great Gatsby"
        }

        # Left
        self.table = QTableWidget()
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels([
        "Book Number",
        "Book Title"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.layout = QHBoxLayout(self)
        self.layout.addWidget(self.table)

    def fill_table(self, data=None):
        data = self.data if not data else data
        for desc, price in data.items():
            self.table.insertRow(self.items)
            self.table.setItem(self.items, 1, QTableWidgetItem(desc))
            self.table.setItem(self.items, 1, QTableWidgetItem(price))
