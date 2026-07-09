from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class MessageBubble(QFrame):
    def __init__(self, text: str, is_user: bool = True):
        super().__init__()

        layout = QVBoxLayout(self)

        label = QLabel(text)
        label.setWordWrap(True)

        layout.addWidget(label)

        if is_user:
            self.setObjectName("userBubble")
        else:
            self.setObjectName("aiBubble")