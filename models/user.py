import enum
import uuid
from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, Enum, Integer, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database.connection import Base


class UserRole(str, enum.Enum):
    ADMIN = "admin"
    USER = "user"


class user_model(Base):
    __tablename__ = "users"

    id = Column(
        PGUUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,  # auto generate UUID
        index=True,
    )
    first_name = Column(String(50))
    last_name = Column(String(50))
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    password = Column(String)
    created_at = Column(DateTime, server_default=func.now())
    is_active = Column(Boolean, default=True)
    role = Column(Enum(UserRole), default=UserRole.USER)
    updated_at = Column(
        DateTime, nullable=True, server_default=func.now(), onupdate=func.now()
    )

    # one to one relationship

    profile = relationship("profile_model", back_populates="user", uselist=False)
    address = relationship(
        "address_model", back_populates="user", cascade="all, delete-orphan"
    )
    # models/user.py — add this inside user_model class
    orders = relationship("order_model", back_populates="user")
