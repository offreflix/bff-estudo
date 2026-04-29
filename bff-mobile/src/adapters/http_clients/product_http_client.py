from __future__ import annotations

import httpx
from ...domain.entities.product import Product
from ...domain.ports.product_service import ProductServicePort


class HttpxProductClient(ProductServicePort):
    def __init__(self, client: httpx.AsyncClient, base_url: str):
        self._client = client
        self._base_url = base_url.rstrip("/")

    def _parse(self, data: dict) -> Product:
        return Product(
            id=data["id"],
            name=data["name"],
            price=data["price"],
            stock=data["stock"],
            category=data.get("category"),
        )

    async def list_products(self) -> list[Product]:
        response = await self._client.get(f"{self._base_url}/products")
        response.raise_for_status()
        return [self._parse(p) for p in response.json()]

    async def get_product(self, product_id: int) -> Product | None:
        response = await self._client.get(f"{self._base_url}/products/{product_id}")
        if response.status_code == 404:
            return None
        response.raise_for_status()
        return self._parse(response.json())

    async def search_products(self, query: str) -> list[Product]:
        response = await self._client.get(f"{self._base_url}/products/search", params={"q": query})
        response.raise_for_status()
        return [self._parse(p) for p in response.json()]
