from __future__ import annotations

from ...domain.entities.product import Product
from ...domain.ports.product_service import ProductServicePort


class GetCatalog:
    def __init__(self, product_service: ProductServicePort):
        self._products = product_service

    async def execute(self) -> list[Product]:
        return await self._products.list_products()
