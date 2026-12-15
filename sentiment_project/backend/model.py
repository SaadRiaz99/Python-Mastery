import sqlite3

def get_connection():
    return sqlite3.connect("grocery.db")


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT,
            quantity INTEGER,
            total_price REAL
        )
    """)

    conn.commit()
    conn.close()


def save_order(name, quantity, total):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO orders
        (product_name, quantity, total_price)
        VALUES (?, ?, ?)
    """, (name, quantity, total))

    conn.commit()
    conn.close()


def get_orders():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")

    orders = cursor.fetchall()

    conn.close()

    return orders