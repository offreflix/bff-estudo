from __future__ import annotations

from dataclasses import dataclass, field
from .user import User
from .product import Product


@dataclass
class DashboardView:
    user: User
    featured_products: list[Product] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
