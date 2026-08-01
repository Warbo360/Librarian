from PySide6.QtWidgets import QDialog, QFormLayout, QHBoxLayout, QLineEdit, QMessageBox, QPushButton


class AddLibraryDialog(QDialog):
    def __init__(self, parent = None):
        super().__init__()
        self.setWindowTitle("Add New Library")
        self.resize(300, 120)
        self.form_layout: QFormLayout = QFormLayout(self)
        self.name_input: QLineEdit = QLineEdit()
        self.name_input.setPlaceholderText("e.g., Sci-Fi Vault, History Room, etc")
        self.form_layout.addRow("Library Name:", self.name_input)
        
        # ===================== #
        # === Button Layout === #
        # ===================== #

        self.button_layout: QHBoxLayout = QHBoxLayout()
        self.save_button: QPushButton =  QPushButton("Create")
        self.cancel_button: QPushButton = QPushButton("Cancel")
        self.button_layout.addWidget(self.save_button)
        self.button_layout.addWidget(self.cancel_button)
        
        # ======================================== #
        # === Add Button Layout to Form Layout === #
        # ======================================== #

        self.form_layout.addRow(self.button_layout)

        # ======================================== #
        # === Connect visual to visual methods === #
        # ======================================== #

        self.cancel_button.clicked.connect(self.reject)
        self.save_button.clicked.connect(self._validate_and_accept)

    def _validate_and_accept(self):
        if not self.name_input.text().strip():
            QMessageBox.warning(self, "Validation Error", "A library name is required")
            return
        self.accept()

    def get_library_name(self) -> str:
        return self.name_input.text().strip()
