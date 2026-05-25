from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import *

from db import get_orders, search_products


class ManagerWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Панель менеджера')

        self.resize(1200, 700)

        main_layout = QVBoxLayout()

        filters_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            'Поиск по названию'
        )

        self.brand_input = QLineEdit()
        self.brand_input.setPlaceholderText(
            'Фильтр по бренду'
        )

        self.sort_box = QComboBox()

        self.sort_box.addItems([
            'Без сортировки',
            'Цена по возрастанию',
            'Цена по убыванию'
        ])

        search_btn = QPushButton('Применить')

        search_btn.clicked.connect(
            self.load_products
        )

        filters_layout.addWidget(
            self.search_input
        )

        filters_layout.addWidget(
            self.brand_input
        )

        filters_layout.addWidget(
            self.sort_box
        )

        filters_layout.addWidget(
            search_btn
        )

        self.products_table = QTableWidget()

        self.products_table.setColumnCount(7)

        self.products_table.setHorizontalHeaderLabels([
            'ID',
            'Название',
            'Бренд',
            'Размер',
            'Цена',
            'Скидка',
            'Количество'
        ])

        self.orders_table = QTableWidget()

        self.orders_table.setColumnCount(5)

        self.orders_table.setHorizontalHeaderLabels([
            'ID',
            'Клиент',
            'Товар',
            'Количество',
            'Статус'
        ])

        main_layout.addLayout(filters_layout)

        main_layout.addWidget(
            QLabel('Товары')
        )

        main_layout.addWidget(
            self.products_table
        )

        main_layout.addWidget(
            QLabel('Заказы')
        )

        main_layout.addWidget(
            self.orders_table
        )

        self.setLayout(main_layout)

        self.load_products()

        self.load_orders()

    def load_products(self):

        search = self.search_input.text()

        brand = self.brand_input.text()

        sort = ''

        if self.sort_box.currentIndex() == 1:
            sort = 'asc'

        elif self.sort_box.currentIndex() == 2:
            sort = 'desc'

        products = search_products(
            search,
            brand,
            sort
        )

        self.products_table.setRowCount(
            len(products)
        )

        for row_index, product in enumerate(products):

            self.products_table.setItem(
                row_index,
                0,
                QTableWidgetItem(str(product['id']))
            )

            self.products_table.setItem(
                row_index,
                1,
                QTableWidgetItem(product['title'])
            )

            self.products_table.setItem(
                row_index,
                2,
                QTableWidgetItem(product['brand'])
            )

            self.products_table.setItem(
                row_index,
                3,
                QTableWidgetItem(str(product['size']))
            )

            self.products_table.setItem(
                row_index,
                4,
                QTableWidgetItem(str(product['price']))
            )

            self.products_table.setItem(
                row_index,
                5,
                QTableWidgetItem(f"{product['discount']}%")
            )

            self.products_table.setItem(
                row_index,
                6,
                QTableWidgetItem(str(product['quantity']))
            )

            if product['discount'] > 15:

                for col in range(
                        self.products_table.columnCount()
                ):

                    item = self.products_table.item(
                        row_index,
                        col
                    )

                    if item:
                        item.setBackground(
                            QColor('#2E8B57')
                        )

    def load_orders(self):

        orders = get_orders()

        self.orders_table.setRowCount(
            len(orders)
        )

        for row_index, order in enumerate(orders):

            self.orders_table.setItem(
                row_index,
                0,
                QTableWidgetItem(str(order['id']))
            )

            self.orders_table.setItem(
                row_index,
                1,
                QTableWidgetItem(order['customer_name'])
            )

            self.orders_table.setItem(
                row_index,
                2,
                QTableWidgetItem(order['title'])
            )

            self.orders_table.setItem(
                row_index,
                3,
                QTableWidgetItem(str(order['amount']))
            )

            self.orders_table.setItem(
                row_index,
                4,
                QTableWidgetItem(order['status'])
            )
