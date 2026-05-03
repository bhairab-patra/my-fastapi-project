import uuid

from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import Session, relationship

from database.connection import Base


class address_model(Base):
    __tablename__ = "address"

    id = Column(
        PGUUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,  # ✅ UUID not Integer!
        nullable=False,
    )
    address = Column(String)
    user_id = Column(PGUUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    user = relationship("user_model", back_populates="address")
