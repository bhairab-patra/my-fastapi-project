import uuid

from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import Session, relationship

from database.connection import Base


class profile_model(Base):
    __tablename__ = "profiles"

    id = Column(PGUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    bio = Column(String(200), nullable=True)
    address = Column(String(200), nullable=True)
    avatar = Column(String, nullable=True)

    # ✅ THIS IS THE MISSING PART!
    user_id = Column(
        PGUUID(as_uuid=True),
        ForeignKey("users.id"),  # ← links to users table
        unique=True,  # ← one-to-one!
        nullable=False,
    )

    # ✅ Back reference
    user = relationship("user_model", back_populates="profile")
