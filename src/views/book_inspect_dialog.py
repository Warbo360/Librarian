from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QDialog, QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout
from src.view_models import MainAppViewModel

def get_high_contrast_text_style() -> str:
    scheme = QApplication.instance().styleHints().colorScheme()
    if scheme == Qt.ColorScheme.Dark:
        return "color: #FAFAFA; font-size: 12px; background: transparent;"
    else:
        return "color: #222222: font-size: 12px; background: transparent;"


class BookInspectorDialog(QDialog):
    def __init__(self, view_model: MainAppViewModel, parent = None):
        super().__init__()
        
        # ============================== #
        # === Bind ViewModel to View === #
        # ============================== #

        self.view_model = view_model

        # ====================================== #
        # === Sets Window Title  & Size ======== #
        # ====================================== #

        self.setWindowTitle(f"Book Details - {self.view_model.active_book_title}")
        self.resize(380, 240)

        # ========================== #
        # === Init of the Layout === #
        # ========================== #

        self.dialog_layout = QVBoxLayout(self)
        self.dialog_layout.setSpacing(12)
        text_style = get_high_contrast_text_style()

        # ======================================== #
        # === Init and Styling of Title Header === #
        # ======================================== #

        title_color = "#FFFFFF" if "color: #FAFAFA" in text_style else "#111111"
        self.title_header = QLabel(f"{self.view_model.active_book_title}")
        self.title_header.setStyleSheet(f"font-size: 16px; font-weight: bold; color: {title_color};")
        self.title_header.setWordWrap(True)
        self.dialog_layout.addWidget(self.title_header)

        # ========================================== #
        # === Init and Styling of H-Divider Line === #
        # ========================================== #

        self.divider = QFrame()
        self.divider.setFrameShape(QFrame.Shape.HLine)
        self.divider.setFrameShadow(QFrame.Shadow.Sunken)
        self.dialog_layout.addWidget(self.divider)

        # ==================================== #
        # === Read-Only MetaData Summaries === #
        # ==================================== #

        self.author_text = QLabel(f"<b>Author:</b> {self.view_model.active_book_author}")
        self.isbn_text = QLabel(f"<b>ISBN:</b> {self.view_model.active_book_isbn}")
        self.pages_text = QLabel(f"<b>Page Count:</b> {self.view_model.active_book_page_count_display}")
        self.genres_label = QLabel(f"<b>Genres:</b> {self.view_model.active_book_genres_display}")
        self.genres_label.setWordWrap(True)

        # ==================================================================== #
        # === Batch Styling for Read-Only MetaData and Init into the class === #
        # ==================================================================== #

        for label in [self.author_text, self.isbn_text, self.pages_text, self.genres_label]:
            label.setStyleSheet(text_style)
            self.dialog_layout.addWidget(label)

        # ====================== #
        # === Layout Stretch === #
        # ====================== #

        self.dialog_layout.addStretch()

        # ========================== #
        # === Close Panel Button === #
        # ========================== #

        self.close_button_layout = QHBoxLayout()
        self.close_button_layout.addStretch()
        self.close_button = QPushButton("Close View")
        self.close_button.setFixedWidth(100)
        self.close_button_layout.addWidget(self.close_button)
        self.dialog_layout.addLayout(self.close_button_layout)

        # =============================== #
        # === Connecting Visual Close === #
        # =============================== #

        self.close_button.clicked.connect(self.accept)
