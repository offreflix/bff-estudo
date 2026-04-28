from __future__ import annotations

from pydantic import BaseModel
from ...domain.entities.product import Product


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    stock: int
    category: str | None

    @classmethod
    def from_entity(cls, product: Product) -> "ProductResponse":
        return cls(
            id=product.id,
            name=product.name,
            price=product.price,
            stock=product.stock,
            category=product.category,
        )


class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int
    category: str | None = None


class StockUpdate(BaseModel):
    quantity: int
