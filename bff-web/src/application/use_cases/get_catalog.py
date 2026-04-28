from __future__ import annotations

from ...domain.entities.catalog import CatalogProduct
from ...domain.ports.product_service import ProductServicePort


def _format_price(price: float) -> str:
    parts = f"{price:,.2f}".split(".")
    integer = parts[0].replace(",", ".")
    return f"R$ {integer},{parts[1]}"


class GetCatalog:
    def __init__(self, product_service: ProductServicePort):
        self._products = product_service

    async def execute(self) -> list[CatalogProduct]:
        products = await self._products.list_products()
        return [
            CatalogProduct(
                id=p.id,
                name=p.name,
                price=p.price,
                price_formatted=_format_price(p.price),
                stock=p.stock,
                category=p.category,
            )
            for p in products
        ]
