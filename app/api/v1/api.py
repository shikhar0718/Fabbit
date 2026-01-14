from .products.routes import router as product_router
from fastapi import APIRouter

api_router= APIRouter()

api_router.include_router(
    product_router,
    prefix="/products",
    tags=["Products"]
    )
