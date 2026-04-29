from __future__ import annotations

from typing import Optional
import strawberry
from strawberry.fastapi import GraphQLRouter

from ..application.use_cases.get_dashboard import GetDashboard
from ..application.use_cases.get_catalog import GetCatalog
from ..application.use_cases.search_catalog import SearchCatalog
from ..application.use_cases.get_profile import GetProfile


@strawberry.type(description="Authenticated user data returned by the BFF.")
class UserType:
    id: int = strawberry.field(description="Unique user identifier.")
    name: str = strawberry.field(description="Full display name.")
    avatar: Optional[str] = strawberry.field(description="URL of the user's avatar image. Null when not set.")
    preferences: list[str] = strawberry.field(description="List of preference tags chosen by the user.")


@strawberry.type(description="Product item from the catalog.")
class ProductType:
    id: int = strawberry.field(description="Unique product identifier.")
    name: str = strawberry.field(description="Product display name.")
    price: float = strawberry.field(description="Price in BRL as a float (e.g. 29.9).")
    stock: int = strawberry.field(description="Available units in stock.")
    category: Optional[str] = strawberry.field(description="Product category. Null when uncategorised.")


@strawberry.type(description="Home-screen data aggregated from user and product APIs in a single round-trip.")
class DashboardType:
    user: UserType = strawberry.field(description="The requesting user.")
    featured_products: list[ProductType] = strawberry.field(
        description="Up to 4 featured products for the home carousel."
    )
    errors: list[str] = strawberry.field(
        description="Partial-error messages (e.g. 'Products service unavailable'). "
        "Non-empty when a downstream API fails but user data is still available."
    )


def build_schema(
    get_dashboard: GetDashboard,
    get_catalog: GetCatalog,
    search_catalog: SearchCatalog,
    get_profile: GetProfile,
) -> GraphQLRouter:
    @strawberry.type
    class Query:
        @strawberry.field(
            description=(
                "Returns home-screen data for a user: profile info and up to 4 featured products. "
                "Both downstream APIs are called in parallel. "
                "If the products API is unavailable the field `errors` will contain a message "
                "and `featuredProducts` will be empty — the user data is still returned. "
                "Returns `null` when the user is not found."
            )
        )
        async def dashboard(self, user_id: int) -> Optional[DashboardType]:
            view = await get_dashboard.execute(user_id)
            if view is None:
                return None
            return DashboardType(
                user=UserType(
                    id=view.user.id,
                    name=view.user.name,
                    avatar=view.user.avatar,
                    preferences=view.user.preferences,
                ),
                featured_products=[
                    ProductType(
                        id=p.id,
                        name=p.name,
                        price=p.price,
                        stock=p.stock,
                        category=p.category,
                    )
                    for p in view.featured_products
                ],
                errors=view.errors,
            )

        @strawberry.field(description="Returns the full product catalog.")
        async def catalog(self) -> list[ProductType]:
            products = await get_catalog.execute()
            return [
                ProductType(
                    id=p.id,
                    name=p.name,
                    price=p.price,
                    stock=p.stock,
                    category=p.category,
                )
                for p in products
            ]

        @strawberry.field(
            description="Full-text search across the catalog by product name. "
            "Returns an empty list when nothing matches."
        )
        async def search_catalog(self, q: str) -> list[ProductType]:
            products = await search_catalog.execute(q)
            return [
                ProductType(
                    id=p.id,
                    name=p.name,
                    price=p.price,
                    stock=p.stock,
                    category=p.category,
                )
                for p in products
            ]

        @strawberry.field(
            description="Returns profile data for a user. Returns `null` when the user is not found."
        )
        async def profile(self, user_id: int) -> Optional[UserType]:
            user = await get_profile.execute(user_id)
            if user is None:
                return None
            return UserType(
                id=user.id,
                name=user.name,
                avatar=user.avatar,
                preferences=user.preferences,
            )

    schema = strawberry.Schema(query=Query)
    # allow_queries_via_get enables quick curl/browser testing without a POST body
    return GraphQLRouter(schema, allow_queries_via_get=True)
