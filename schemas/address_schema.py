from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field


class AddressCreate(BaseModel):
    address: str = Field(..., examples=["Nobel Nest"])

    class Config:
        from_attributes = True


class AddressResponse(BaseModel):
    id: UUID
    address: str

    class Config:
        from_attributes = True
