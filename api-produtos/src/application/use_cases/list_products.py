from __future__ import annotations

from ...domain.entities.product import Product
from ...domain.repositories.product_repository import ProductRepository


class ListProducts:
    def __init__(self, repository: ProductRepository):
        self._repository = repository

    def execute(self) -> list[Product]:
        return self._repository.list()
