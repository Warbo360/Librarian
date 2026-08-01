from PySide6.QtWidgets import QDialog, QFormLayout, QHBoxLayout, QLineEdit, QMessageBox, QPushButton, QSpinBox

class AddBookDialog(QDialog):
    def __init__(self, parent = None):
        super().__init__()
        self.setWindowTitle("Add New Book To Library")
        self.resize(350, 250)

        self.layout_form: QFormLayout = QFormLayout(self)

        self.title_input: QLineEdit = QLineEdit()
        self.author_input: QLineEdit = QLineEdit()
        self.isbn_input: QLineEdit = QLineEdit()
        self.pages_input: QSpinBox = QSpinBox()
        self.pages_input.setRange(0, 10000)
        self.pages_input.setValue(0)
        self.genres_input: QLineEdit = QLineEdit()
        self.genres_input.setPlaceholderText("Classic, Sci-Fi, Fiction")
        self.img_input: QLineEdit = QLineEdit()
        self.img_input.setPlaceholderText("assets/default_book_image.png")

        self.layout_form.addRow("Book Title:", self.title_input)
        self.layout_form.addRow("Author Name:", self.author_input)
        self.layout_form.addRow("ISBN Number:", self.isbn_input)
        self.layout_form.addRow("Page Count:", self.pages_input)
        self.layout_form.addRow("Genres (Comma Sep):", self.genres_input)
        self.layout_form.addRow("Cover Art Path:", self.img_input)

        self.button_layout: QHBoxLayout = QHBoxLayout()
        self.save_button: QPushButton = QPushButton("Save Button")
        self.cancel_button: QPushButton = QPushButton("Cancel")

        self.button_layout.addWidget(self.save_button)
        self.button_layout.addWidget(self.cancel_button)
        self.layout_form.addRow(self.button_layout)

        self.cancel_button.clicked.connect(self.reject)
        self.save_button.clicked.connect(self._validate_and_accept)

    def _validate_and_accept(self):
        if not self.title_input.text().strip():
            QMessageBox.warning(self, "Validation Error", "No book title set which is required")
            return
        self.accept()

    def get_form_data(self) -> dict:
        raw_genres = self.genres_input.text()
        genres_list = [str(g).strip() for g in raw_genres.split(",") if g.strip()]
        img_path = self.img_input.text().strip() or "assets/default_book_image.png"
        isbn_input = self.isbn_input.text().strip() if self.isbn_input.text().strip() else None

        return {
            "title": self.title_input.text().strip(),
            "author": self.author_input.text().strip(),
            "isbn": isbn_input,
            "pages": self.pages_input.value(),
            "genres": genres_list,
            "image": img_path,
            "book_id": None
        }








