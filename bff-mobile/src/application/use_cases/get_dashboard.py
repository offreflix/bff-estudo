from __future__ import annotations

import asyncio
from ...domain.entities.dashboard import DashboardView
from ...domain.ports.user_service import UserServicePort
from ...domain.ports.product_service import ProductServicePort

FEATURED_LIMIT = 4


class GetDashboard:
    def __init__(self, user_service: UserServicePort, product_service: ProductServicePort):
        self._users = user_service
        self._products = product_service

    async def execute(self, user_id: int) -> DashboardView | None:
        user_result, products_result = await asyncio.gather(
            self._users.get_user(user_id),
            self._products.list_products(),
            return_exceptions=True,
        )

        if isinstance(user_result, Exception) or user_result is None:
            return None

        errors: list[str] = []
        featured = []

        if isinstance(products_result, Exception):
            errors.append("Products service unavailable")
        else:
            featured = products_result[:FEATURED_LIMIT]

        return DashboardView(user=user_result, featured_products=featured, errors=errors)
