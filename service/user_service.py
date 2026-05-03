from datetime import datetime
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from core.exceptions import AppException
from core.response import StandardResponse, error_response
from core.security import (create_access_token, decode_access_token,
                           has_password, verify_password)
from models.address import address_model
from models.profile import profile_model
from models.user import user_model
from repository.user_repository import create_user, login_user, toggle_active
from schemas.address_schema import AddressCreate, AddressResponse
from schemas.profile_schema import ProfileCreate
from schemas.token import RefreshRequest
from schemas.user import PasswordReset, UserLogin, UserRegister, UserResponse


def register_user(user: UserRegister, db: Session):
    return create_user(db, user)


def login_users(user: UserLogin, db: Session):
    return login_user(db, user)


def is_active_user(user_id: str, db: Session):
    return toggle_active(user_id, db)


def get_users(db: Session):
    users = db.query(user_model).all()

    if not users:
        return error_response(message="No users found or user list is empty")

    return StandardResponse(
        message="",
        data=[
            {
                "id": u.id,
                "first_name": u.first_name,
                "last_name": u.last_name,
                "email": u.email,
                "phone": u.phone,
                "is_active": u.is_active,
                "created_at": str(u.created_at),
                "updated_at": str(u.updated_at),
                "profile": {
                    "bio": u.profile.bio if u.profile else None,
                    "address": u.profile.address if u.profile else None,
                    "avatar": u.profile.avatar if u.profile else None,
                },
                "address": [  # ✅ list of addresses!
                    {"id": str(a.id), "address": a.address}
                    for a in u.address  # ✅ loop all addresses
                ],
            }
            for u in users
        ],
    )


def get_singel_user(user_id: UUID, db: Session):

    user_exist = db.query(user_model).filter(user_model.id == user_id).first()

    if not user_exist:
        raise AppException(404, "User not found")

    return StandardResponse(
        success=True,
        message="User found",
        data=user_exist,  # ✅ Pydantic converts automatically!
    )


def update(user: UserResponse, user_id: str, db: Session):

    get_user = db.query(user_model).filter(user_model.id == user_id).first()

    if not get_user:
        return error_response(message="User not found", data=None)

    if user.first_name:
        get_user.first_name = user.first_name
    if user.last_name:
        get_user.last_name = user.last_name
    if user.phone:
        get_user.phone = user.phone
    if user.address:
        get_user.address = user.address

    db.commit()
    db.refresh(get_user)

    return StandardResponse(
        message="user updated",
        data={
            "first_name": get_user.first_name,
            "last_name": get_user.last_name,
            "phone": get_user.phone,
            "address": get_user.address,
        },
    )


def update_password(data: PasswordReset, user_id: str, db: Session):

    user = db.query(user_model).filter(user_model.id == user_id).first()

    if not user:
        return error_response(message="No user found")

    # ✅ Bug 3: verify old password is correct first
    if not verify_password(data.old_password, user.password):
        return error_response(message="Old password is incorrect")

    # ✅ check new and confirm password match
    if data.new_password != data.confirm_password:
        return error_response(message="New password and confirm password do not match")

    user.password = has_password(data.confirm_password)
    db.commit()
    db.refresh(user)

    return StandardResponse(message="Password updated successfully", data=None)


# Create profile for user
def create_profile(user_id: UUID, data: ProfileCreate, db: Session):
    # Check user exists
    user = db.query(user_model).filter(user_model.id == user_id).first()
    if not user:
        return error_response(message="User not found")

    # Check profile already exists
    if user.profile:
        return error_response(message="Profile already exists!")

    new_profile = profile_model(
        bio=data.bio, address=data.address, user_id=user_id  # ✅ link to user
    )
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return StandardResponse(
        message="Profile created",
        data={
            "id": str(new_profile.id),
            "bio": new_profile.bio,
            "user_id": str(new_profile.user_id),
        },
    )


def create_address(id: UUID, data: AddressCreate, db: Session):

    user = db.query(user_model).filter(user_model.id == id).first()

    if not user:
        raise AppException(404, "No userfpund")

    # ✅ address object banao
    new_address = address_model(address=data.address, user_id=id)

    db.add(new_address)
    db.commit()
    db.refresh(new_address)
    return new_address

    # ✅ Return StandardResponse — not raw object!
    # return StandardResponse(
    #     success = True,
    #     message = "Address created successfully",  # ← this was missing!
    #     data    = AddressResponse.model_validate(new_address).model_dump()
    # )
