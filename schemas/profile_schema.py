# schemas/profile_schema.py
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field


class ProfileCreate(BaseModel):
    bio: Optional[str] = Field(None, max_length=200, description="User bio")
    address: Optional[str] = Field(None, max_length=200, description="User address")
    avatar: Optional[str] = Field(None, description="Avatar image URL")


class ProfileResponse(BaseModel):
    id: UUID
    bio: Optional[str] = None
    address: Optional[str] = None
    avatar: Optional[str] = None
    user_id: UUID

    class Config:
        from_attributes = True


class ProfileUpdate(BaseModel):
    bio: Optional[str] = Field(None, max_length=200)
    address: Optional[str] = Field(None, max_length=200)
    avatar: Optional[str] = Field(None)
