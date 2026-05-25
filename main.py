import sys
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication
from ui.login_window import LoginWindow


app = QApplication(sys.argv)

with open('styles.qss', 'r', encoding='utf-8') as file:
    app.setStyleSheet(file.read())

app.setWindowIcon(QIcon('assets/icon.png'))

window = LoginWindow()
window.show()

sys.exit(app.exec())
