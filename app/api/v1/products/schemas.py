from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    slug:str
    price: int 
    discount_price: Optional[int]=None
    stock_quantity:int 

    is_active: bool = True
    is_featured:bool = False
    is_customizable:bool = False
    

class ProductResponse(BaseModel):
    id:int 
    name:str
    description:str | None
    slug:str
    price:int
    discount_price:int | None
    stock_quantity:int 

    is_active:bool
    is_featured:bool
    is_customizable:bool

    created_at:datetime
    updated_at: datetime
    
