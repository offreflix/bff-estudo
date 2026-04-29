from __future__ import annotations

from abc import ABC, abstractmethod
from ..entities.product import Product


class ProductServicePort(ABC):
    @abstractmethod
    async def list_products(self) -> list[Product]: ...

    @abstractmethod
    async def get_product(self, product_id: int) -> Product | None: ...

    @abstractmethod
    async def search_products(self, query: str) -> list[Product]: ...
