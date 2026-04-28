from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from ..domain.entities.user import User
from ..domain.repositories.user_repository import UserRepository


class SQLiteUserRepository(UserRepository):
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
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    avatar TEXT,
                    preferences TEXT
                )
            """)
            if conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
                conn.executemany(
                    "INSERT INTO users (name, avatar, preferences) VALUES (?, ?, ?)",
                    [
                        ("Alice", "https://i.pravatar.cc/150?u=alice", "dark-mode,notifications"),
                        ("Bruno", "https://i.pravatar.cc/150?u=bruno", "light-mode"),
                        ("Carol", "https://i.pravatar.cc/150?u=carol", "dark-mode,newsletter"),
                    ],
                )
                conn.commit()

    def _row_to_entity(self, row) -> User:
        preferences = row["preferences"].split(",") if row["preferences"] else []
        return User(id=row["id"], name=row["name"], avatar=row["avatar"], preferences=preferences)

    def list(self) -> list[User]:
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM users").fetchall()
        return [self._row_to_entity(r) for r in rows]

    def get(self, user_id: int) -> User | None:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        return self._row_to_entity(row) if row else None

    def create(self, name: str, avatar: str | None, preferences: list[str]) -> User:
        prefs_str = ",".join(preferences)
        with self._connect() as conn:
            cursor = conn.execute(
                "INSERT INTO users (name, avatar, preferences) VALUES (?, ?, ?)",
                (name, avatar, prefs_str),
            )
            conn.commit()
            row = conn.execute("SELECT * FROM users WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return self._row_to_entity(row)

    def update(self, user_id: int, name: str | None, avatar: str | None, preferences: list[str] | None) -> User | None:
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
            if not row:
                return None
            updated_name = name if name is not None else row["name"]
            updated_avatar = avatar if avatar is not None else row["avatar"]
            updated_prefs = ",".join(preferences) if preferences is not None else row["preferences"]
            conn.execute(
                "UPDATE users SET name = ?, avatar = ?, preferences = ? WHERE id = ?",
                (updated_name, updated_avatar, updated_prefs, user_id),
            )
            conn.commit()
            row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        return self._row_to_entity(row)
