import sys
import unittest
from PySide6.QtGui import QGuiApplication, QPixmap
from src.model import Book
from src.view_models import BookViewModel

app = QGuiApplication(sys.argv)

class TestBookViewModelGetImage(unittest.TestCase):
    def test_book_view_model_get_image(self):
        book1 = Book("book1", "path/to/image", None, "Fake Author Here")
        book_view_model1 = BookViewModel(book1)
        self.assertEqual(
            QPixmap(book1.image_path).toImage(),
            QPixmap(book_view_model1.book.image_path).toImage()
        )
