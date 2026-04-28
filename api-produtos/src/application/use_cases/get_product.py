from __future__ import annotations

from ...domain.entities.product import Product
from ...domain.repositories.product_repository import ProductRepository


class GetProduct:
    def __init__(self, repository: ProductRepository):
        self._repository = repository

    def execute(self, product_id: int) -> Product | None:
        return self._repository.get(product_id)
