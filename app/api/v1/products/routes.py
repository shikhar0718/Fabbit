from fastapi import APIRouter
from .schemas import ProductCreate,ProductResponse
from datetime import datetime

router = APIRouter()


@router.post("/", response_model=ProductResponse)
def create_product(product: ProductCreate):
    return {
        "id": 1,
        "name": product.name,
        "description": product.description,
        "price": product.price,
        "is_active": product.is_active,
        "created_at": datetime.now()
    }
