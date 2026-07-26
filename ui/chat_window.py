from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTextEdit,
    QLineEdit,
    QPushButton
)

from PySide6.QtCore import Qt

from ai.ollama_client import ask_ai


class ChatWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.history = []

        self.setWindowTitle("AI Chat")
        self.resize(900, 600)

        self.setStyleSheet("""
            QWidget {
                background-color: #202123;
                color: white;
                font-size: 14px;
            }

            QTextEdit {
                background-color: #343541;
                border: none;
                padding: 10px;
            }

            QLineEdit {
                background-color: #40414f;
                border-radius: 8px;
                padding: 10px;
                color: white;
            }

            QPushButton {
                background-color: #10a37f;
                border-radius: 8px;
                padding: 10px;
            }

            QPushButton:hover {
                background-color: #0e8f70;
            }
        """)

        layout = QVBoxLayout()

        self.chat_box = QTextEdit()
        self.chat_box.setReadOnly(True)

        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText(
            "Message AI..."
        )

        self.send_button = QPushButton("Send")

        self.send_button.clicked.connect(
            self.send_message
        )

        # Press Enter to send
        self.input_box.returnPressed.connect(
            self.send_message
        )

        layout.addWidget(self.chat_box)
        layout.addWidget(self.input_box)
        layout.addWidget(self.send_button)

        self.setLayout(layout)


    def send_message(self):

        message = self.input_box.text()

        if not message:
            return

        self.chat_box.append(
            f"\nYou:\n{message}\n"
        )

        self.input_box.clear()

        answer = ask_ai(
            message,
            self.history
        )

        self.chat_box.append(
            f"\nAI:\n{answer}\n"
        )

        self.history.append(
            {
                "role": "user",
                "content": message
            }
        )

        self.history.append(
            {
                "role": "assistant",
                "content": answer
            }
        )