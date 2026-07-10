from PySide6.QtWidgets import QGraphicsView, QGraphicsScene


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
