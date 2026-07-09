from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt

from app.ui.input_area import InputArea


class ChatArea(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel("🧠 BlockchainAI")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Your AI Blockchain Mentor")
        subtitle.setAlignment(Qt.AlignCenter)

        layout.addStretch()

        layout.addWidget(title)
        layout.addWidget(subtitle)

        layout.addStretch()

        self.input_area = InputArea()

        layout.addWidget(self.input_area)

        self.setLayout(layout)