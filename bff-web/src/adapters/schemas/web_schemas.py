from __future__ import annotations

from pydantic import BaseModel
from ...domain.entities.dashboard import DashboardView
from ...domain.entities.catalog import CatalogProduct
from ...domain.entities.user import User


class UserSchema(BaseModel):
    id: int
    name: str
    avatar: str | None
    preferences: list[str]


class FeaturedProductSchema(BaseModel):
    id: int
    name: str
    price_formatted: str
    stock: int
    category: str | None


class DashboardResponse(BaseModel):
    user: UserSchema
    featured_products: list[FeaturedProductSchema]
    errors: list[str]

    @classmethod
    def from_entity(cls, view: DashboardView) -> DashboardResponse:
        return cls(
            user=UserSchema(
                id=view.user.id,
                name=view.user.name,
                avatar=view.user.avatar,
                preferences=view.user.preferences,
            ),
            featured_products=[
                FeaturedProductSchema(
                    id=p.id,
                    name=p.name,
                    price_formatted=f"R$ {p.price:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
                    stock=p.stock,
                    category=p.category,
                )
                for p in view.featured_products
            ],
            errors=view.errors,
        )


class CatalogProductResponse(BaseModel):
    id: int
    name: str
    price: float
    price_formatted: str
    stock: int
    category: str | None

    @classmethod
    def from_entity(cls, product: CatalogProduct) -> CatalogProductResponse:
        return cls(**product.__dict__)


class UserProfileResponse(BaseModel):
    id: int
    name: str
    avatar: str | None
    preferences: list[str]

    @classmethod
    def from_entity(cls, user: User) -> UserProfileResponse:
        return cls(**user.__dict__)
