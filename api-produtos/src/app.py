from fastapi import FastAPI
from .adapters.sqlite_repo import SQLiteProductRepository
from .adapters.http_router import build_router
from .application.use_cases.list_products import ListProducts
from .application.use_cases.get_product import GetProduct
from .application.use_cases.search_products import SearchProducts
from .application.use_cases.update_product_stock import UpdateProductStock

repository = SQLiteProductRepository("products.db")

app = FastAPI(title="Products API")
app.include_router(build_router(
    ListProducts(repository),
    GetProduct(repository),
    SearchProducts(repository),
    UpdateProductStock(repository),
))
