from PySide6.QtCore import Signal
from PySide6.QtGui import QAction, Qt
from PySide6.QtWidgets import QDockWidget, QHBoxLayout, QHeaderView, QLabel, QMainWindow, QMenu, QMenuBar, QMessageBox, QSizePolicy, QStatusBar, QTableView, QTableWidget, QTableWidgetItem, QWidget

class MainWindow(QMainWindow):
    def __init__(self, widget):
        super().__init__()
        self.setWindowTitle("Librarian")

        # Central Widget
        self.setCentralWidget(widget)

        # Sub-Widgets
        self.about_message: QMessageBox = QMessageBox(self)
        self.about_message.setText("Thanks for using Librarian!")
        self.about_message.resize(100, 100)

        # Menu bar and menu bar sub-menus
        self.menu_bar: QMenuBar = self.menuBar()
        self.file_menu: QMenu = self.menu_bar.addMenu("File")
        self.import_menu: QMenu = self.menu_bar.addMenu("Import")
        self.export_menu: QMenu = self.menu_bar.addMenu("Export")
        self.setting_menu: QMenu = self.menu_bar.addMenu("Settings")
        self.view_menu: QMenu = self.menu_bar.addMenu("View")
        self.help_menu: QMenu = self.menu_bar.addMenu("Help")

        # Menu bar and sub-menu actions signals
        exit_action: QAction = self.file_menu.addAction("Exit", self.close)
        about_action: QAction = self.help_menu.addAction("About")

        # Status bar

        self.status_bar: QStatusBar = self.statusBar()
        status_bar_label: QLabel = QLabel()
        status_bar_label.setText("This is a label for the status bar")
        self.status_bar.addPermanentWidget(status_bar_label, 1)

        # Menu bar and sub-menu action slots
        about_action.triggered.connect(lambda: self.about_message.show())

class CentralMainWinWidget(QWidget):
    def __init__(self):
        super().__init__()

        # Test data

        self.data: dict[str, str] = {
            "Book 1": "The Great Gatsby",
            "Book2": "The Lord of the Rings"
        }

        self.table: QTableWidget = QTableWidget()
        self.table.setRowCount(len(self.data))
        self.table.setColumnCount(len(self.data))
        self.table.setHorizontalHeaderLabels(["Book Entry", "Book Title"])
        self.fill_table()

    def fill_table(self):
        for key in self.data:
            book_entry: QTableWidgetItem = QTableWidgetItem(key)
            book_title: QTableWidgetItem = QTableWidgetItem(self.data[key])
            self.table.setItem(0, 0, book_entry)
            self.table.setItem(1, 1, book_title)

