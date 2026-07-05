from PySide6.QtGui import QAction
from PySide6.QtWidgets import QLabel, QMainWindow, QMenu, QMenuBar, QStatusBar

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Librarian")

        # Menu bar and menu bar sub-menus
        self.menu_bar: QMenuBar = self.menuBar()
        self.file_menu: QMenu = self.menu_bar.addMenu("File")
        self.import_menu: QMenu = self.menu_bar.addMenu("Import")
        self.export_menu: QMenu = self.menu_bar.addMenu("Export")
        self.setting_menu: QMenu = self.menu_bar.addMenu("Settings")
        self.view_menu: QMenu = self.menu_bar.addMenu("View")
        exit_action: QAction = self.file_menu.addAction("Exit", self.close)

        # Status bar

        self.status_bar: QStatusBar = self.statusBar()
        status_bar_label: QLabel = QLabel()
        status_bar_label.setText("This is a label for the status bar")
        self.status_bar.addPermanentWidget(status_bar_label, 1)

        # Normal view right click context menu

        # Can not be made if not toolbars are dock widgets and returns None
        # instead thus erroring the exit_action QAction below
        # self.right_click_context_menu: QMenu = self.createPopupMenu()
        # exit_action_contect : QAction = (
        #     self.right_click_context_menu.addAction("Exit", self.close)
        # )
