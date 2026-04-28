from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query
from ..application.use_cases.get_dashboard import GetDashboard
from ..application.use_cases.get_catalog import GetCatalog
from ..application.use_cases.search_catalog import SearchCatalog
from ..application.use_cases.get_profile import GetProfile
from .schemas.web_schemas import DashboardResponse, CatalogProductResponse, UserProfileResponse


def build_router(
    get_dashboard: GetDashboard,
    get_catalog: GetCatalog,
    search_catalog: SearchCatalog,
    get_profile: GetProfile,
) -> APIRouter:
    router = APIRouter()

    @router.get("/dashboard/{user_id}", response_model=DashboardResponse)
    async def dashboard(user_id: int):
        view = await get_dashboard.execute(user_id)
        if not view:
            raise HTTPException(status_code=404, detail="User not found")
        return DashboardResponse.from_entity(view)

    @router.get("/catalog/search", response_model=list[CatalogProductResponse])
    async def catalog_search(q: str = Query(..., min_length=1)):
        products = await search_catalog.execute(q)
        return [CatalogProductResponse.from_entity(p) for p in products]

    @router.get("/catalog", response_model=list[CatalogProductResponse])
    async def catalog():
        products = await get_catalog.execute()
        return [CatalogProductResponse.from_entity(p) for p in products]

    @router.get("/profile/{user_id}", response_model=UserProfileResponse)
    async def profile(user_id: int):
        user = await get_profile.execute(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return UserProfileResponse.from_entity(user)

    return router
