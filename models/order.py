import uuid
from datetime import datetime

from sqlalchemy import (Column, DateTime, Float, ForeignKey, Integer, String, Table)
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database.connection import Base

order_product_table = Table(
    "order_products",
    Base.metadata,
    Column(
        "order_id",
        PGUUID(as_uuid=True),
        ForeignKey("orders.id"),
        primary_key=True,  # ✅ composite primary key
    ),
    Column(
        "product_id",
        PGUUID(as_uuid=True),
        ForeignKey("products.id"),
        primary_key=True,  # ✅ composite primary key
    ),
)


class order_model(Base):
    __tablename__ = "orders"

    id = Column(PGUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    status = Column(String, default="pending")
    total = Column(Float, default=0.0)
    created_at = Column(DateTime, server_default=func.now())
    user_id = Column(PGUUID(as_uuid=True), ForeignKey("users.id"), nullable=False)  # ✅
    products = relationship(
        "product_model", secondary=order_product_table, back_populates="orders"
    )
    user = relationship("user_model", back_populates="orders")
