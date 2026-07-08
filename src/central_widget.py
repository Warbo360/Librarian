from PySide6.QtWidgets import QTableWidget, QTableWidgetItem

class CentralDataWidget(QTableWidget):
    def __init__(self):
        super().__init__()
        
        # test data
        self.data = {
        "Book 1": "The Lord of the Rings",
        "Book 2": "The Hobbit"
        }

        self.setRowCount(len(self.data))
        self.setColumnCount(len(self.data))
        self.setHorizontalHeaderLabels(["Entry Number", "Book Title"])

        for key in self.data:
            book_number = QTableWidgetItem(key)
            book_title = QTableWidgetItem(self.data[key])
            self.setItem(0, 0, book_number)
            self.setItem(0, 0, book_title)
