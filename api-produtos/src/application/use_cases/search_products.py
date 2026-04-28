from __future__ import annotations

from ...domain.entities.product import Product
from ...domain.repositories.product_repository import ProductRepository


class SearchProducts:
    def __init__(self, repository: ProductRepository):
        self._repository = repository

    def execute(self, query: str) -> list[Product]:
        return self._repository.search(query)
