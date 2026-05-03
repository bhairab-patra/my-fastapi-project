from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from core.dependencies import get_current_user
from core.limiter import limiter  # ✅ not from main.py anymore!
from core.logger import get_logger
from core.response import StandardResponse, success_response
from core.security import create_refresh_token, decode_access_token
from database.connection import get_db
from schemas.address_schema import AddressCreate, AddressResponse
from schemas.profile_schema import ProfileCreate
from schemas.token import RefreshRequest
from schemas.user import (PasswordReset, UserLogin, UserRegister, UserResponse,
                          UserUpdate)
from service.user_service import (create_address, create_profile,
                                  get_singel_user, get_users, is_active_user,
                                  login_users, register_user, update,
                                  update_password)

logger = get_logger("user_router")

user_router = APIRouter(prefix="/api/v1/user", tags=["user"])


@user_router.post("/register")
@limiter.limit("5/minute")
def user_register(request: Request, user: UserRegister, db: Session = Depends(get_db)):
    logger.info(f"Register attempt for email: {user.email}")
    return register_user(user, db)


@user_router.post("/login", status_code=status.HTTP_200_OK)
@limiter.limit("5/minute")
def user_login(request: Request, user: UserLogin, db: Session = Depends(get_db)):
    return login_users(user, db)


@user_router.get("/users")
def get_all_user(db: Session = Depends(get_db)):
    return get_users(db)


@user_router.get(
    "/{user_id}", response_model=StandardResponse[UserResponse], status_code=200
)
def get_user(user_id: UUID, db: Session = Depends(get_db)):
    return get_singel_user(user_id, db)


@user_router.put("/user_update/{user_id}")
def update_user(user: UserUpdate, user_id: str, db: Session = Depends(get_db)):
    return update(user, user_id, db)


@user_router.put("/password_reset/{user_id}")
def password_reset(data: PasswordReset, user_id: str, db: Session = Depends(get_db)):
    return update_password(data, user_id, db)


@user_router.get("/me")
def get_user(current_user=Depends(get_current_user)):
    return {
        "id": current_user.id,
        "first_name": current_user.first_name,
        "last_name": current_user.last_name,
        "email": current_user.email,
    }


@user_router.put("/toggle-active/{user_id}")
def active_user(user_id: str, db: Session = Depends(get_db)):
    logger.info(f"The id is ------- {user_id}")
    return is_active_user(user_id, db)


@user_router.post("/refresh")
def refresh_access_token(request: RefreshRequest):  # ← different name!
    payload = decode_access_token(request.refresh_token)

    # ✅ Issue new access token only
    new_access_token: str = create_refresh_token(
        data={
            "id": payload.get("id"),
            "first_name": payload.get("first_name"),
            "email": payload.get("email"),
        }
    )

    return success_response(
        message="Token refreshed successfully",
        data={"access_token": new_access_token, "token_type": "bearer"},
    )


@user_router.post("/create_profile")
def create_user_profile(
    user_id: UUID, data: ProfileCreate, db: Session = Depends(get_db)
):
    return create_profile(user_id, data, db)


@user_router.post(
    "/add_address/{user_id}", response_model=AddressResponse, status_code=200
)
def add_addeess(user_id: UUID, addess: AddressCreate, db: Session = Depends(get_db)):
    return create_address(user_id, addess, db)
