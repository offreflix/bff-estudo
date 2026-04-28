from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from ..domain.entities.product import Product
from ..domain.repositories.product_repository import ProductRepository


class SQLiteProductRepository(ProductRepository):
    def __init__(self, db_path: str):
        self._db_path = db_path
        self._init_db()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()

    def _init_db(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL,
                    stock INTEGER NOT NULL,
                    category TEXT
                )
            """)
            existing_cols = {row[1] for row in conn.execute("PRAGMA table_info(products)").fetchall()}
            if "category" not in existing_cols:
                conn.execute("ALTER TABLE products ADD COLUMN category TEXT")
                conn.commit()
            if conn.execute("SELECT COUNT(*) FROM products").fetchone()[0] == 0:
                conn.executemany(
                    "INSERT INTO products (name, price, stock, category) VALUES (?, ?, ?, ?)",
                    [
                        ("Mechanical Keyboard", 349.90, 15, "peripherals"),
                        ("Wireless Mouse", 129.50, 42, "peripherals"),
                        ('24" Monitor', 1199.00, 8, "displays"),
                        ("USB Headset", 89.90, 30, "audio"),
                    ],
                )
                conn.commit()

    def _row_to_entity(self, row) -> Product:
        return Product(
            id=row["id"],
            name=row["name"],
            price=row["price"],
            stock=row["stock"],
            category=row["category"],
        )

    def list(self) -> list[Product]:
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM products").fetchall()
        return [self._row_to_entity(r) for r in rows]

    def get(self, product_id: int) -> Product | None:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        return self._row_to_entity(row) if row else None

    def search(self, query: str) -> list[Product]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM products WHERE name LIKE ? OR category LIKE ?",
                (f"%{query}%", f"%{query}%"),
            ).fetchall()
        return [self._row_to_entity(r) for r in rows]

    def update_stock(self, product_id: int, quantity: int) -> Product | None:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
            if not row:
                return None
            conn.execute("UPDATE products SET stock = ? WHERE id = ?", (quantity, product_id))
            conn.commit()
            row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        return self._row_to_entity(row)
