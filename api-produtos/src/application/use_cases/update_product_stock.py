from __future__ import annotations

from ...domain.entities.product import Product
from ...domain.repositories.product_repository import ProductRepository


class UpdateProductStock:
    def __init__(self, repository: ProductRepository):
        self._repository = repository

    def execute(self, product_id: int, quantity: int) -> Product | None:
        return self._repository.update_stock(product_id, quantity)
