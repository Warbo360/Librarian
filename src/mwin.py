from PySide6.QtGui import QAction
from PySide6.QtWidgets import QLabel, QMainWindow, QMenu, QMenuBar, QMessageBox, QStatusBar, QWidget

class MainWindow(QMainWindow):
    def __init__(self, central_widget: QWidget | None = None):
        super().__init__()
        self.setWindowTitle("Librarian")
        
        if central_widget:
            self.setCentralWidget(central_widget)

        # Sub-Widgets
        self.about_message: QMessageBox = QMessageBox(self)
        self.about_message.setText("Thanks for using Librarian!")

        # Menu bar and menu bar sub-menus
        self.menu_bar: QMenuBar = self.menuBar()
        self.file_menu: QMenu = self.menu_bar.addMenu("File")
        self.edit_menu: QMenu = self.menu_bar.addMenu("Edit")
        self.import_menu: QMenu = self.menu_bar.addMenu("Import")
        self.export_menu: QMenu = self.menu_bar.addMenu("Export")
        self.setting_menu: QMenu = self.menu_bar.addMenu("Settings")
        self.view_menu: QMenu = self.menu_bar.addMenu("View")
        self.help_menu: QMenu = self.menu_bar.addMenu("Help")

        # Status bar

        self.status_bar: QStatusBar = self.statusBar()
        status_bar_label: QLabel = QLabel()
        status_bar_label.setText("This is a label for the status bar")
        self.status_bar.addPermanentWidget(status_bar_label, 1)

        # Menu bar and sub-menu actions signals
        exit_action: QAction = self.file_menu.addAction("Exit", self.close)
        about_action: QAction = self.help_menu.addAction("About")
        add_book_action: QAction = self.edit_menu.addAction("Add Book")
        add_library_action: QAction = self.edit_menu.addAction("Add Library")

        # Menu bar and sub-menu action slots
        about_action.triggered.connect(lambda: self.about_message.show())
        add_book_action.triggered.connect(
            lambda: print(f"Hello!")
        )
        add_library_action.triggered.connect(
            lambda: print(f"I still need to build a dialog box to add a lib!")
        )
