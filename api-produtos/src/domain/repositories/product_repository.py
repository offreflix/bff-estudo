from __future__ import annotations

from abc import ABC, abstractmethod
from ..entities.product import Product


class ProductRepository(ABC):
    @abstractmethod
    def list(self) -> list[Product]: ...

    @abstractmethod
    def get(self, product_id: int) -> Product | None: ...

    @abstractmethod
    def search(self, query: str) -> list[Product]: ...

    @abstractmethod
    def update_stock(self, product_id: int, quantity: int) -> Product | None: ...
