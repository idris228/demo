from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import *

from db import get_products


class ProductsWindow(QWidget):
    def __init__(self, role='guest'):
        super().__init__()

        self.role = role

        self.setWindowTitle('Просмотр товаров')

        self.resize(1000, 600)

        layout = QVBoxLayout()

        role_label = QLabel(f'Текущая роль: {role}')

        self.table = QTableWidget()

        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            'ID',
            'Название',
            'Бренд',
            'Размер',
            'Цена',
            'Скидка',
            'Количество'
        ])

        self.table.horizontalHeader().setStretchLastSection(True)

        layout.addWidget(role_label)
        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_products()

    def load_products(self):
        products = get_products()

        self.table.setRowCount(len(products))

        for row_index, product in enumerate(products):

            self.table.setItem(
                row_index,
                0,
                QTableWidgetItem(str(product['id']))
            )

            self.table.setItem(
                row_index,
                1,
                QTableWidgetItem(product['title'])
            )

            self.table.setItem(
                row_index,
                2,
                QTableWidgetItem(product['brand'])
            )

            self.table.setItem(
                row_index,
                3,
                QTableWidgetItem(str(product['size']))
            )

            self.table.setItem(
                row_index,
                4,
                QTableWidgetItem(str(product['price']))
            )

            self.table.setItem(
                row_index,
                5,
                QTableWidgetItem(f"{product['discount']}%")
            )

            self.table.setItem(
                row_index,
                6,
                QTableWidgetItem(str(product['quantity']))
            )

            if product['discount'] > 15:

                for col in range(self.table.columnCount()):

                    item = self.table.item(row_index, col)

                    if item:
                        item.setBackground(
                            QColor('#2E8B57')
                        )
