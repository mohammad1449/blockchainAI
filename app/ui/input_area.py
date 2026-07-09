from PySide6.QtWidgets import QWidget, QHBoxLayout, QLineEdit, QPushButton


class InputArea(QWidget):
    def __init__(self):
        super().__init__()

        layout = QHBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("درباره بلاکچین هر سؤالی داری بپرس...")

        self.send_button = QPushButton("➤")

        layout.addWidget(self.input)
        layout.addWidget(self.send_button)

        self.setLayout(layout)