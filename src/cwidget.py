from PySide6.QtWidgets import QGraphicsView, QGraphicsScene, QGridLayout, QLabel
from PySide6.QtGui import QPixmap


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
        layout = QGridLayout()
        self.setLayout(layout)

        for i in range(3):
            label = QLabel()
            pixmap = QPixmap('test_pics/test.jpg')
            label.setPixmap(pixmap)
            label.setScaledContents(True)
            label.setFixedSize(125, 175)
            layout.addWidget(label, i, 0, 2, 0)

    def add_book_pix(self, image: str, layout: QGridLayout) -> None:
        if image.endswith(("png", "jpg", "jpeg", "jfif", "svg")):
            new_label: QLabel = QLabel(self)
            pixmap: QPixmap = QPixmap(image)
            new_label.setPixmap(pixmap)
            layout.addWidget(new_label)
        else:
            return None

    def remove_pix(self, layout: QGridLayout, label: QLabel):
        layout.removeWidget(label)
