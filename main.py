import sys

from PySide6.QtWidgets import QApplication

from ui.chat_window import ChatWindow


app = QApplication(sys.argv)

window = ChatWindow()
window.show()

sys.exit(app.exec())