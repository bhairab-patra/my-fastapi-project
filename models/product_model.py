import uuid

from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database.connection import Base
from models.order import order_product_table


class product_model(Base):
    __tablename__ = "products"

    id = Column(
        PGUUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,  # auto generate UUID
        index=True,
    )
    product_name = Column(String, unique=True)
    product_price = Column(String)
    product_category = Column(String, unique=True, index=True)
    product_description = Column(String(500), nullable=True)  # ✅ add this!
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(
        DateTime, nullable=True, server_default=func.now(), onupdate=func.now()
    )

    orders = relationship(
        "order_model", secondary=order_product_table, back_populates="products"
    )
