from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CatalogProduct:
    id: int
    name: str
    price: float
    price_formatted: str
    stock: int
    category: str | None
