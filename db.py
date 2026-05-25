import pymysql


def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='root',
        database='shoe_store',
        cursorclass=pymysql.cursors.DictCursor
    )


def login_user(login, password):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            sql = """
            SELECT * FROM users
            WHERE login=%s AND password=%s
            """

            cursor.execute(sql, (login, password))

            return cursor.fetchone()

    finally:
        conn.close()


def get_products():
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM products")
            return cursor.fetchall()

    finally:
        conn.close()


def search_products(search='', brand='', sort=''):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            sql = """
            SELECT * FROM products
            WHERE title LIKE %s
            """

            params = [f'%{search}%']

            if brand:
                sql += " AND brand=%s"
                params.append(brand)

            if sort == 'asc':
                sql += " ORDER BY price ASC"

            elif sort == 'desc':
                sql += " ORDER BY price DESC"

            cursor.execute(sql, params)

            return cursor.fetchall()

    finally:
        conn.close()


def add_product(
        title,
        brand,
        size,
        price,
        discount,
        quantity,
        description
):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            sql = """
            INSERT INTO products(
                title,
                brand,
                size,
                price,
                discount,
                quantity,
                description
            )
            VALUES(%s,%s,%s,%s,%s,%s,%s)
            """

            cursor.execute(sql, (
                title,
                brand,
                size,
                price,
                discount,
                quantity,
                description
            ))

            conn.commit()

    finally:
        conn.close()


def update_product(
        product_id,
        title,
        brand,
        size,
        price,
        discount,
        quantity,
        description
):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            sql = """
            UPDATE products
            SET title=%s,
                brand=%s,
                size=%s,
                price=%s,
                discount=%s,
                quantity=%s,
                description=%s
            WHERE id=%s
            """

            cursor.execute(sql, (
                title,
                brand,
                size,
                price,
                discount,
                quantity,
                description,
                product_id
            ))

            conn.commit()

    finally:
        conn.close()


def delete_product(product_id):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute(
                "DELETE FROM products WHERE id=%s",
                (product_id,)
            )

            conn.commit()

    finally:
        conn.close()


def get_orders():
    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            sql = """
            SELECT orders.id,
                   customer_name,
                   amount,
                   status,
                   products.title
            FROM orders
            JOIN products
            ON products.id = orders.product_id
            """

            cursor.execute(sql)

            return cursor.fetchall()

    finally:
        conn.close()


def delete_order(order_id):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute(
                "DELETE FROM orders WHERE id=%s",
                (order_id,)
            )

            conn.commit()

    finally:
        conn.close()
