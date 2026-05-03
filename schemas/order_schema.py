# schemas/order_schema.py
from datetime import datetime
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel


class ProductInOrder(BaseModel):
    id: UUID
    product_name: str
    product_price: float

    class Config:
        from_attributes = True


class OrderCreate(BaseModel):
    product_ids: List[UUID]  # ✅ list of product IDs to add


class OrderResponse(BaseModel):
    id: UUID
    status: str
    total: float
    created_at: datetime
    products: List[ProductInOrder] = []  # ✅ nested products

    class Config:
        from_attributes = True
