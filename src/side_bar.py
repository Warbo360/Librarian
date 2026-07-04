from PySide6.QtWidgets import QWidget

class SideBar(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.items: int = 0
