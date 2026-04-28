from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Product:
    id: int
    name: str
    price: float
    stock: int
    category: str | None = None
