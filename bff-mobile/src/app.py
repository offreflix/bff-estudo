from __future__ import annotations

from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .adapters.http_clients.user_http_client import HttpxUserClient
from .adapters.http_clients.product_http_client import HttpxProductClient
from .adapters.graphql_schema import build_schema
from .application.use_cases.get_dashboard import GetDashboard
from .application.use_cases.get_catalog import GetCatalog
from .application.use_cases.search_catalog import SearchCatalog
from .application.use_cases.get_profile import GetProfile

USERS_API = "http://localhost:8001"
PRODUCTS_API = "http://localhost:8002"

_DESCRIPTION = """
## BFF Mobile — GraphQL API

Este serviço agrega dados das APIs de **Usuários** (`:8001`) e **Produtos** (`:8002`)
em um único endpoint GraphQL otimizado para clientes móveis.

### Como testar

Acesse o **GraphiQL Playground** em [`/graphql`](/graphql) para explorar o schema
e executar queries interativamente.

### Queries disponíveis

| Query | Argumentos | Descrição |
|---|---|---|
| `dashboard` | `userId: Int!` | Perfil do usuário + até 4 produtos em destaque (chamadas paralelas) |
| `catalog` | — | Catálogo completo de produtos |
| `searchCatalog` | `q: String!` | Busca textual no catálogo |
| `profile` | `userId: Int!` | Dados de perfil do usuário |

### Exemplos de query

```graphql
# Dashboard — home screen
query Dashboard($uid: Int!) {
  dashboard(userId: $uid) {
    user { id name avatar preferences }
    featuredProducts { id name price stock category }
    errors
  }
}

# Catálogo completo
query Catalog {
  catalog { id name price stock category }
}

# Busca no catálogo
query Search($q: String!) {
  searchCatalog(q: $q) { id name price stock category }
}

# Perfil do usuário
query Profile($uid: Int!) {
  profile(userId: $uid) { id name avatar preferences }
}
```

### Teste via curl (GET)

```bash
# Catálogo completo
curl "http://localhost:8084/graphql?query={catalog{id,name,price,stock,category}}"

# Busca
curl "http://localhost:8084/graphql?query={searchCatalog(q:\\"notebook\\"){id,name,price}}"

# Perfil
curl "http://localhost:8084/graphql?query={profile(userId:1){id,name,avatar,preferences}}"
```
"""


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with httpx.AsyncClient(timeout=10.0) as http_client:
        user_service = HttpxUserClient(http_client, USERS_API)
        product_service = HttpxProductClient(http_client, PRODUCTS_API)

        graphql_router = build_schema(
            GetDashboard(user_service, product_service),
            GetCatalog(product_service),
            SearchCatalog(product_service),
            GetProfile(user_service),
        )

        app.include_router(graphql_router, prefix="/graphql")

        yield


app = FastAPI(
    title="BFF Mobile",
    description=_DESCRIPTION,
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", include_in_schema=False)
async def root():
    return JSONResponse({
        "service": "BFF Mobile",
        "graphql_playground": "http://localhost:8084/graphql",
        "openapi_docs": "http://localhost:8084/docs",
        "upstream": {
            "users_api": USERS_API,
            "products_api": PRODUCTS_API,
        },
        "example_queries": {
            "catalog_via_get": (
                "http://localhost:8084/graphql"
                "?query={catalog{id,name,price,stock,category}}"
            ),
            "profile_via_get": (
                "http://localhost:8084/graphql"
                "?query={profile(userId:1){id,name,avatar,preferences}}"
            ),
            "search_via_get": (
                "http://localhost:8084/graphql"
                "?query={searchCatalog(q:\"notebook\"){id,name,price}}"
            ),
        },
    })
