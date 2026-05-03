from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field


class product_schemas(BaseModel):
    product_name: str = (Field(..., max_length=50),)
    product_price: str = (Field(..., max_length=50),)
    product_category: str = (Field(..., max_length=6),)
    product_description: str = Field(
        ..., max_length=100, description="Product description"
    )

    class Config:
        from_attributes = True


# schemas/product_schema.py
class ProductResponse(BaseModel):
    id: UUID
    product_name: str
    product_price: float
    product_category: str
    product_description: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True  # ✅ reads SQLAlchemy object directly
