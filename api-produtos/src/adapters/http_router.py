from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query
from ..application.use_cases.list_products import ListProducts
from ..application.use_cases.get_product import GetProduct
from ..application.use_cases.search_products import SearchProducts
from ..application.use_cases.update_product_stock import UpdateProductStock
from .schemas.product_schemas import ProductResponse, StockUpdate


def build_router(
    list_products: ListProducts,
    get_product: GetProduct,
    search_products: SearchProducts,
    update_product_stock: UpdateProductStock,
) -> APIRouter:
    router = APIRouter(prefix="/products")

    # /search must be declared before /{product_id} to avoid "search" being matched as an id
    @router.get("/search", response_model=list[ProductResponse])
    def search(q: str = Query(..., min_length=1)):
        return [ProductResponse.from_entity(p) for p in search_products.execute(q)]

    @router.get("", response_model=list[ProductResponse])
    def list_all():
        return [ProductResponse.from_entity(p) for p in list_products.execute()]

    @router.get("/{product_id}", response_model=ProductResponse)
    def get_one(product_id: int):
        product = get_product.execute(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return ProductResponse.from_entity(product)

    @router.patch("/{product_id}/stock", response_model=ProductResponse)
    def patch_stock(product_id: int, body: StockUpdate):
        product = update_product_stock.execute(product_id, body.quantity)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return ProductResponse.from_entity(product)

    return router
