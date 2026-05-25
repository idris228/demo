from PyQt6.QtWidgets import *

from db import get_orders


class OrdersWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Заказы')

        self.resize(900, 500)

        layout = QVBoxLayout()

        self.table = QTableWidget()

        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels([
            'ID',
            'Клиент',
            'Товар',
            'Количество',
            'Статус'
        ])

        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_orders()

    def load_orders(self):

        orders = get_orders()

        self.table.setRowCount(
            len(orders)
        )

        for row_index, order in enumerate(orders):

            self.table.setItem(
                row_index,
                0,
                QTableWidgetItem(
                    str(order['id'])
                )
            )

            self.table.setItem(
                row_index,
                1,
                QTableWidgetItem(
                    order['customer_name']
                )
            )

            self.table.setItem(
                row_index,
                2,
                QTableWidgetItem(
                    order['title']
                )
            )

            self.table.setItem(
                row_index,
                3,
                QTableWidgetItem(
                    str(order['amount'])
                )
            )

            self.table.setItem(
                row_index,
                4,
                QTableWidgetItem(
                    order['status']
                )
            )
