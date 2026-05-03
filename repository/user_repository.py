from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from core.exceptions import AppException
from core.logger import get_logger
from core.response import success_response
from core.security import (create_access_token, create_refresh_token,
                           has_password, verify_password)
from models.user import user_model
from schemas.user import UserLogin, UserRegister

logger = get_logger(__name__)


def create_user(db: Session, user_data: UserRegister):

    logger.info(f"Register attempt for email: {user_data.email}")

    existing = db.query(user_model).filter(user_model.email == user_data.email).first()

    if existing:
        logger.warning(f"Email already exists: {user_data.email}")
        raise AppException(status_code=400, detail="Email already registered")

    db_user = user_model(
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        email=user_data.email,
        phone=user_data.phone,
        password=has_password(user_data.password),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    logger.info(f"User registered successfully: {db_user.email}")
    return success_response(message="User registered successfully", data=db_user)


def login_user(db: Session, login_data: UserLogin):

    is_user_exist = (
        db.query(user_model).filter(user_model.email == login_data.email).first()
    )

    if not is_user_exist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    if not is_user_exist.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Account is disabled"
        )

    if not verify_password(login_data.password, is_user_exist.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect password"
        )

    access_token: str = create_access_token(
        data={
            "id": str(is_user_exist.id),
            "first_name": is_user_exist.first_name,
            "email": is_user_exist.email,
        }
    )

    refresh_token: str = create_refresh_token(
        data={
            "id": str(is_user_exist.id),
            "first_name": is_user_exist.first_name,
            "email": is_user_exist.email,
        }
    )

    return {
        "message": "Login Successful",
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "user": {
            "id": is_user_exist.id,
            "first_name": is_user_exist.first_name,
            "last_name": is_user_exist.last_name,
            "email": is_user_exist.email,
        },
    }


def toggle_active(user_id: str, db: Session):

    user = db.query(user_model).filter(user_model.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )

    user.is_active = not user.is_active
    db.commit()
    db.refresh(user)
    return {
        "message": f"User {'activated' if user.is_active else 'deactivated'} successfully",
        "is_active": user.is_active,
    }
