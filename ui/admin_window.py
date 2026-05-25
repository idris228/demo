from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import *

from db import (
    add_product,
    delete_order,
    delete_product,
    get_orders,
    get_products,
    update_product
)


class AdminWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            'Панель администратора'
        )

        self.resize(1200, 700)

        main_layout = QVBoxLayout()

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

        self.products_table.cellClicked.connect(
            self.select_product
        )

        form_layout = QFormLayout()

        self.title_input = QLineEdit()

        self.brand_input = QLineEdit()

        self.size_input = QLineEdit()

        self.price_input = QLineEdit()

        self.discount_input = QLineEdit()

        self.quantity_input = QLineEdit()

        self.description_input = QTextEdit()

        form_layout.addRow(
            'Название',
            self.title_input
        )

        form_layout.addRow(
            'Бренд',
            self.brand_input
        )

        form_layout.addRow(
            'Размер',
            self.size_input
        )

        form_layout.addRow(
            'Цена',
            self.price_input
        )

        form_layout.addRow(
            'Скидка',
            self.discount_input
        )

        form_layout.addRow(
            'Количество',
            self.quantity_input
        )

        form_layout.addRow(
            'Описание',
            self.description_input
        )

        buttons_layout = QHBoxLayout()

        add_btn = QPushButton('Добавить')

        update_btn = QPushButton(
            'Редактировать'
        )

        delete_btn = QPushButton(
            'Удалить'
        )

        add_btn.clicked.connect(
            self.create_product
        )

        update_btn.clicked.connect(
            self.edit_product
        )

        delete_btn.clicked.connect(
            self.remove_product
        )

        buttons_layout.addWidget(add_btn)

        buttons_layout.addWidget(update_btn)

        buttons_layout.addWidget(delete_btn)

        self.orders_table = QTableWidget()

        self.orders_table.setColumnCount(5)

        self.orders_table.setHorizontalHeaderLabels([
            'ID',
            'Клиент',
            'Товар',
            'Количество',
            'Статус'
        ])

        delete_order_btn = QPushButton(
            'Удалить заказ'
        )

        delete_order_btn.clicked.connect(
            self.remove_order
        )

        main_layout.addWidget(
            QLabel('Товары')
        )

        main_layout.addWidget(
            self.products_table
        )

        main_layout.addLayout(
            form_layout
        )

        main_layout.addLayout(
            buttons_layout
        )

        main_layout.addWidget(
            QLabel('Заказы')
        )

        main_layout.addWidget(
            self.orders_table
        )

        main_layout.addWidget(
            delete_order_btn
        )

        self.setLayout(main_layout)

        self.load_products()

        self.load_orders()

    def load_products(self):

        products = get_products()

        self.products_table.setRowCount(
            len(products)
        )

        for row_index, product in enumerate(products):

            self.products_table.setItem(
                row_index,
                0,
                QTableWidgetItem(
                    str(product['id'])
                )
            )

            self.products_table.setItem(
                row_index,
                1,
                QTableWidgetItem(
                    product['title']
                )
            )

            self.products_table.setItem(
                row_index,
                2,
                QTableWidgetItem(
                    product['brand']
                )
            )

            self.products_table.setItem(
                row_index,
                3,
                QTableWidgetItem(
                    str(product['size'])
                )
            )

            self.products_table.setItem(
                row_index,
                4,
                QTableWidgetItem(
                    str(product['price'])
                )
            )

            self.products_table.setItem(
                row_index,
                5,
                QTableWidgetItem(
                    f"{product['discount']}%"
                )
            )

            self.products_table.setItem(
                row_index,
                6,
                QTableWidgetItem(
                    str(product['quantity'])
                )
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
                QTableWidgetItem(
                    str(order['id'])
                )
            )

            self.orders_table.setItem(
                row_index,
                1,
                QTableWidgetItem(
                    order['customer_name']
                )
            )

            self.orders_table.setItem(
                row_index,
                2,
                QTableWidgetItem(
                    order['title']
                )
            )

            self.orders_table.setItem(
                row_index,
                3,
                QTableWidgetItem(
                    str(order['amount'])
                )
            )

            self.orders_table.setItem(
                row_index,
                4,
                QTableWidgetItem(
                    order['status']
                )
            )

    def create_product(self):

        add_product(
            self.title_input.text(),
            self.brand_input.text(),
            int(self.size_input.text()),
            float(self.price_input.text()),
            int(self.discount_input.text()),
            int(self.quantity_input.text()),
            self.description_input.toPlainText()
        )

        self.load_products()

    def select_product(self):

        row = self.products_table.currentRow()

        self.title_input.setText(
            self.products_table.item(
                row,
                1
            ).text()
        )

        self.brand_input.setText(
            self.products_table.item(
                row,
                2
            ).text()
        )

        self.size_input.setText(
            self.products_table.item(
                row,
                3
            ).text()
        )

        self.price_input.setText(
            self.products_table.item(
                row,
                4
            ).text()
        )

        self.discount_input.setText(
            self.products_table.item(
                row,
                5
            ).text().replace('%', '')
        )

        self.quantity_input.setText(
            self.products_table.item(
                row,
                6
            ).text()
        )

    def edit_product(self):

        row = self.products_table.currentRow()

        if row == -1:
            return

        product_id = int(
            self.products_table.item(
                row,
                0
            ).text()
        )

        update_product(
            product_id,
            self.title_input.text(),
            self.brand_input.text(),
            int(self.size_input.text()),
            float(self.price_input.text()),
            int(self.discount_input.text()),
            int(self.quantity_input.text()),
            self.description_input.toPlainText()
        )

        self.load_products()

    def remove_product(self):

        row = self.products_table.currentRow()

        if row == -1:
            return

        product_id = int(
            self.products_table.item(
                row,
                0
            ).text()
        )

        delete_product(product_id)

        self.load_products()

    def remove_order(self):

        row = self.orders_table.currentRow()

        if row == -1:
            return

        order_id = int(
            self.orders_table.item(
                row,
                0
            ).text()
        )

        delete_order(order_id)

        self.load_orders()
