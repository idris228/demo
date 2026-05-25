from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import *

from db import login_user
from ui.admin_window import AdminWindow
from ui.manager_window import ManagerWindow
from ui.products_window import ProductsWindow


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Авторизация')

        self.resize(400, 500)

        layout = QVBoxLayout()

        logo = QLabel()

        pixmap = QPixmap('assets/logo.png')

        logo.setPixmap(
            pixmap.scaled(
                200,
                200,
                Qt.AspectRatioMode.KeepAspectRatio
            )
        )

        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel('ООО "Обувь"')
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.login_input = QLineEdit()
        self.login_input.setPlaceholderText('Логин')

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText('Пароль')

        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        login_btn = QPushButton('Войти')

        guest_btn = QPushButton('Войти как гость')

        login_btn.clicked.connect(self.login)

        guest_btn.clicked.connect(self.open_guest)

        layout.addWidget(logo)
        layout.addWidget(title)
        layout.addWidget(self.login_input)
        layout.addWidget(self.password_input)
        layout.addWidget(login_btn)
        layout.addWidget(guest_btn)

        self.setLayout(layout)

    def login(self):
        login = self.login_input.text()
        password = self.password_input.text()

        user = login_user(login, password)

        if not user:
            QMessageBox.warning(
                self,
                'Ошибка',
                'Неверный логин или пароль'
            )
            return

        role = user['role']

        if role == 'client':
            self.window = ProductsWindow()

        elif role == 'manager':
            self.window = ManagerWindow()

        elif role == 'admin':
            self.window = AdminWindow()

        self.window.show()

        self.close()

    def open_guest(self):
        self.window = ProductsWindow(role='guest')

        self.window.show()

        self.close()
