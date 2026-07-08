from PySide6.QtGui import QAction
from PySide6.QtWidgets import QGraphicsScene, QGraphicsView, QLabel, QMainWindow, QMenu, QMenuBar, QMessageBox, QStatusBar, QWidget

class MainWindow(QMainWindow):
    def __init__(self, central_widget: QWidget | None = None):
        super().__init__()
        self.setWindowTitle("Librarian")
        
        if central_widget:
            self.setCentralWidget(central_widget)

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

class CentralContainerWidget(QGraphicsView):
    def __init__(
            self,
            scene: QGraphicsScene | None = None,
            scene_text: str | None = None
    ):
        super().__init__()
        if scene and scene_text:
            scene.addText(scene_text)
            self.setScene(scene)
            self.show()
        print(f"This is a central container")
