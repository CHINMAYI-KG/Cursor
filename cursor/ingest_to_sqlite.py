import json
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "ecommerce.db"


def load_json(filename: str):
    with open(DATA_DIR / filename, "r", encoding="utf-8") as fh:
        return json.load(fh)


def create_schema(cursor: sqlite3.Cursor):
    cursor.executescript(
        """
        PRAGMA foreign_keys = ON;

        DROP TABLE IF EXISTS payments;
        DROP TABLE IF EXISTS order_items;
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS customers;

        CREATE TABLE customers (
            customer_id TEXT PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            created_at TEXT NOT NULL,
            loyalty_tier TEXT
        );

        CREATE TABLE products (
            product_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );

        CREATE TABLE orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT NOT NULL,
            order_date TEXT NOT NULL,
            status TEXT NOT NULL,
            shipping_method TEXT NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        );

        CREATE TABLE order_items (
            order_item_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            line_total REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );

        CREATE TABLE payments (
            payment_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            payment_date TEXT NOT NULL,
            amount REAL NOT NULL,
            method TEXT NOT NULL,
            status TEXT NOT NULL,
            transaction_ref TEXT NOT NULL UNIQUE,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        );
        """
    )


def insert_all(cursor: sqlite3.Cursor):
    customers = load_json("customers.json")
    products = load_json("products.json")
    orders = load_json("orders.json")
    order_items = load_json("order_items.json")
    payments = load_json("payments.json")

    cursor.executemany(
        """
        INSERT INTO customers (
            customer_id, first_name, last_name, email, phone, created_at, loyalty_tier
        ) VALUES (
            :customer_id, :first_name, :last_name, :email, :phone, :created_at, :loyalty_tier
        );
        """,
        customers,
    )

    cursor.executemany(
        """
        INSERT INTO products (
            product_id, name, category, price, stock, created_at
        ) VALUES (
            :product_id, :name, :category, :price, :stock, :created_at
        );
        """,
        products,
    )

    cursor.executemany(
        """
        INSERT INTO orders (
            order_id, customer_id, order_date, status, shipping_method, total_amount
        ) VALUES (
            :order_id, :customer_id, :order_date, :status, :shipping_method, :total_amount
        );
        """,
        orders,
    )

    cursor.executemany(
        """
        INSERT INTO order_items (
            order_item_id, order_id, product_id, quantity, unit_price, line_total
        ) VALUES (
            :order_item_id, :order_id, :product_id, :quantity, :unit_price, :line_total
        );
        """,
        order_items,
    )

    cursor.executemany(
        """
        INSERT INTO payments (
            payment_id, order_id, payment_date, amount, method, status, transaction_ref
        ) VALUES (
            :payment_id, :order_id, :payment_date, :amount, :method, :status, :transaction_ref
        );
        """,
        payments,
    )


def main():
    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data directory not found: {DATA_DIR}")

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        create_schema(cursor)
        insert_all(cursor)
        conn.commit()
    print(f"Data successfully ingested into {DB_PATH}")


if __name__ == "__main__":
    main()

