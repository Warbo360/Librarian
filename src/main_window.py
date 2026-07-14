from PySide6.QtGui import QAction, Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QMainWindow, QMenu, QMenuBar, QMessageBox, QStatusBar, QWidget
from book_viewer_widget import AddBookDialog, BookViewer, BookWidget
from lib_select_widget import AddLibraryDialog, LibSelect, LibraryWidget

class MainWindow(QMainWindow):
    def __init__(self, central_widget: QWidget | None = None):
        super().__init__()
        self.setWindowTitle("Librarian")

        # Sub-Widgets
        self.about_message: QMessageBox = QMessageBox(self)
        self.about_message.setText("Thanks for using Librarian!")

        # Create center widget and layout that will go in it
        center_widget: QWidget = QWidget()
        layout: QHBoxLayout = QHBoxLayout()

        # Lib Widget
        self.lib_widget: LibSelect = LibSelect()

        ## Book viewer sub-wigdet
        self.book_collection_widget: BookViewer = BookViewer()

        # Adding both sub-wigdets to layout
        layout.addWidget(self.lib_widget)
        layout.addWidget(self.book_collection_widget)

        # adding layout to wrapping central widget
        center_widget.setLayout(layout)

        # Setting wrapper widget as central widget of main window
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
        add_book_action.triggered.connect(self.add_book_dialog)
        add_library_action.triggered.connect(self.add_library_dialog)

    def add_library_dialog(self):
        dialog = AddLibraryDialog(self)
        dialog.show()
        if dialog.exec() and dialog.edit.text():
            self.lib_widget.add_library(LibraryWidget(dialog.edit.text()))

    def add_book_dialog(self):
        dialog = AddBookDialog(self)
        if (
            dialog.exec() and
            dialog.edit.text()
        ):
            if self.lib_widget.currentItem():
                self.book_collection_widget.add_book(
                    BookWidget(
                        dialog.edit.text(),
                        "test_pics/test.jpg",
                    )
                )
            else:
                message = QMessageBox(
                    QMessageBox.Icon.Warning,
                    "No Selected Library",
                    "Cannot add a book with no selected library",
                    QMessageBox.StandardButton.Close,
                    dialog,
                    Qt.WindowType.WindowStaysOnTopHint,
                )
                message.exec()
