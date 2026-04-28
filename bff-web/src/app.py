from __future__ import annotations

from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .adapters.http_clients.user_http_client import HttpxUserClient
from .adapters.http_clients.product_http_client import HttpxProductClient
from .adapters.http_router import build_router
from .application.use_cases.get_dashboard import GetDashboard
from .application.use_cases.get_catalog import GetCatalog
from .application.use_cases.search_catalog import SearchCatalog
from .application.use_cases.get_profile import GetProfile

USERS_API = "http://localhost:8001"
PRODUCTS_API = "http://localhost:8002"


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with httpx.AsyncClient(timeout=10.0) as http_client:
        user_service = HttpxUserClient(http_client, USERS_API)
        product_service = HttpxProductClient(http_client, PRODUCTS_API)

        app.include_router(build_router(
            GetDashboard(user_service, product_service),
            GetCatalog(product_service),
            SearchCatalog(product_service),
            GetProfile(user_service),
        ))

        yield


app = FastAPI(title="BFF Web", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
