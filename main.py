import sys
from PySide6.QtWidgets import QApplication
from src.model import LibManager
from src.view_models.main_book_view_model import MainAppViewModel
from src.views.main_app_view import MainAppWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    model_layer = LibManager()
    model_layer.load_from_json("libraries.json")
    main_view_model = MainAppViewModel(model_layer)
    main_window = MainAppWindow(main_view_model)
    main_window.show()
    sys.exit(app.exec())
