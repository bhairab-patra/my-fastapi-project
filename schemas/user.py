from datetime import datetime
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field

from schemas.address_schema import AddressCreate, AddressResponse
from schemas.order_schema import OrderResponse
from schemas.profile_schema import ProfileResponse


class UserRegister(BaseModel):
    first_name: str = Field(
        ...,
        max_length=10,
        min_length=1,
        examples=["Bhairab"],
        description="This is user fname",
    )
    last_name: str = Field(
        ...,
        max_length=10,
        min_length=1,
        examples=["Patra"],
        description="This is user lname",
    )
    email: str = Field(
        ..., examples=["example@gmail.com"], description="This is user's email"
    )
    phone: str = Field(..., examples=["7503392449"])
    password: str = Field(..., min_length=6, examples=["1234567"])


class UserLogin(BaseModel):
    email: str = Field(
        ..., examples=["example@gmail.com"], description="This is user's email"
    )
    password: str = Field(..., min_length=6, examples=["1234567"])


class UserUpdate(BaseModel):
    first_name: Optional[str] = Field(None, max_length=50)
    last_name: Optional[str] = Field(None, max_length=50)
    phone: Optional[str] = None
    address: Optional[str] = None


class PasswordReset(BaseModel):
    old_password: str = Field(..., min_length=6)
    new_password: str = Field(..., min_length=6)
    confirm_password: str = Field(..., min_length=6)


class UserResponse(BaseModel):
    id: UUID
    first_name: str
    last_name: str
    email: str
    phone: str
    created_at: datetime
    is_active: bool
    address: Optional[str] = None  # ✅ optional
    profile: Optional[ProfileResponse] = None  # ✅ optional + snake_case
    address: List[AddressResponse] = []
    orders: List[OrderResponse] = []  # ✅ add this!

    class Config:
        from_attributes = True
