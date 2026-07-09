from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
)


class Sidebar(QWidget):
    def __init__(self):
        super().__init__()

        self.setFixedWidth(260)

        layout = QVBoxLayout()

        title = QLabel("🧠 BlockchainAI")
        title.setObjectName("sidebarTitle")

        new_chat = QPushButton("➕ New Chat")

        bitcoin = QPushButton("₿ Bitcoin")
        ethereum = QPushButton("⟠ Ethereum")
        crypto = QPushButton("🔐 Cryptography")
        consensus = QPushButton("🌐 Consensus")
        smart = QPushButton("📜 Smart Contracts")
        lab = QPushButton("🧪 Blockchain Lab")
        mentor = QPushButton("🎓 Mentor Mode")
        settings = QPushButton("⚙️ Settings")

        layout.addWidget(title)
        layout.addWidget(new_chat)

        layout.addSpacing(20)

        layout.addWidget(bitcoin)
        layout.addWidget(ethereum)
        layout.addWidget(crypto)
        layout.addWidget(consensus)
        layout.addWidget(smart)
        layout.addWidget(lab)
        layout.addWidget(mentor)

        layout.addStretch()

        layout.addWidget(settings)

        self.setLayout(layout)