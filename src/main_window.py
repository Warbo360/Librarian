from ctypes import LibraryLoader
from os.path import isfile
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QLabel, QMainWindow, QMenu, QMenuBar, QMessageBox, QStatusBar, QWidget
from book_viewer_widget import AddBookDialog, BookViewer, BookWidget, NoLibSelectForBookMessage
from lib_select_widget import AddLibraryDialog, LibSelect, LibraryWidget, NoLibSelectForSaveMessage
import json
from pathlib import Path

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
        save_library_action: QAction = self.file_menu.addAction("Save current library")
        save_libraries_action: QAction = self.file_menu.addAction("Save all libraries")
        about_action: QAction = self.help_menu.addAction("About")
        add_book_action: QAction = self.edit_menu.addAction("Add Book")
        add_library_action: QAction = self.edit_menu.addAction("Add Library")

        # Menu bar and sub-menu action slots
        about_action.triggered.connect(lambda: self.about_message.show())
        add_book_action.triggered.connect(self.add_book_dialog)
        add_library_action.triggered.connect(self.add_library_dialog)
        save_library_action.triggered.connect(self.save_selected_library)
        save_libraries_action.triggered.connect(self.save_all_libraries)
        # self.lib_widget.clicked.connect(pass)

        # Signal for clicking on a particular library in the widget
        self.lib_widget.itemClicked.connect(self.lib_widget.on_library_click)
        self.lib_widget.itemClicked.connect(self.redraw_book_view)
        self.lib_widget.itemClicked.connect(lambda: print("here!"))

    def add_library_dialog(self):
        dialog = AddLibraryDialog(self)
        dialog.show()
        if dialog.exec() and dialog.edit.text():
            self.lib_widget.add_library(LibraryWidget(dialog.edit.text()))

    def add_book_dialog(self):
        if not self.lib_widget.selectedLibrary:
            dialog = NoLibSelectForBookMessage().exec()
            return
        dialog = AddBookDialog(self)
        if (dialog.exec() and dialog.edit.text()):
            self.book_collection_widget.add_book(
                BookWidget(dialog.edit.text(), "test_pics/test.jpg")
            )
            self.lib_widget.selectedLibrary.add_book(
                BookWidget(dialog.edit.text(), "test_pics/test.jpg")
            )

    def save_selected_library(self):
        if not self.lib_widget.selectedLibrary:
            dialog = NoLibSelectForSaveMessage().exec()
            return
        print(self.lib_widget.selectedLibrary.book_list)
        with open("test_save.json", "w") as file:
            json.dump(self.lib_widget.selectedLibrary.to_dict(), file)

    def save_all_libraries(self):
        if not self.lib_widget.libraryList:
            dialog = NoLibSelectForSaveMessage().exec()
            return
        with open("test_save.json", "w") as file:
            library_list = []
            for library in self.lib_widget.libraryList:
                if library:
                    library_list.append(library.to_dict())
            json.dump(library_list, file)

    def load_libraries(self):
        if Path("test_save.json").is_file():
            with open("test_save.json", "r", encoding = "utf-8") as file:
                    libraries = json.load(file)
                    for library in libraries:
                        print(library)
                        self.lib_widget.library_from_dict(library)

    def redraw_book_view(self):
        if self.lib_widget.selectedLibrary:
            print("This Library exists")
            if self.lib_widget.selectedLibrary.book_list:
                print("This library has a book list")
                print(self.book_collection_widget.books)
                print(self.lib_widget.selectedLibrary.book_list)
                self.book_collection_widget.remove_all_books()
                self.book_collection_widget.add_books(
                    self.lib_widget.selectedLibrary.book_list
                )













