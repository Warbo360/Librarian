from PySide6.QtGui import QAction
from PySide6.QtWidgets import QHBoxLayout, QLabel, QMainWindow, QMenu, QMenuBar, QMessageBox, QStatusBar, QWidget
from book_viewer_widget import BookScene, BookViewer, BookWidget
from lib_select_widget import LibSelect, LibraryWidget

class MainWindow(QMainWindow):
    def __init__(self, central_widget: QWidget | None = None):
        super().__init__()
        self.setWindowTitle("Librarian")
        
        # Sub-Widgets
        self.about_message: QMessageBox = QMessageBox(self)
        self.about_message.setText("Thanks for using Librarian!")

        center_widget: QWidget = QWidget()
        layout: QHBoxLayout = QHBoxLayout()
        lib_widget: LibSelect = LibSelect()

        book_collection_widget: BookViewer = BookViewer()
        book_scene: BookScene = BookScene()
        book_widget_1: BookWidget = BookWidget()
        book_scene.add_book(book_widget_1)
        book_collection_widget.setScene(book_scene)

        layout.addWidget(lib_widget)
        layout.addWidget(book_collection_widget)

        center_widget.setLayout(layout)

        self.setCentralWidget(center_widget)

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
            lambda: lib_widget.add_library(
                LibraryWidget(f"Library {lib_widget.count()}")
            )
        )
