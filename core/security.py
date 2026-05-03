from datetime import datetime, timedelta, timezone

import bcrypt
from jose import JWSError, jwt

from core.config import settings


# ─── Password ───────────────────────────────────────────
def has_password(password: str) -> str:
    password_bytes = password[:72].encode("utf-8")
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password_bytes, salt).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    password_bytes = plain_password[:72].encode("utf-8")
    hashed_bytes = hashed_password.encode("utf-8")
    return bcrypt.checkpw(password_bytes, hashed_bytes)  # ✅ same truncation on verify


# ─── JWT ───────────────────────────────────────────


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    print(f"to_encode => {to_encode}")
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update(
        {"iat": datetime.now(timezone.utc), "exp": expire, "type": "access"}
    )
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def create_refresh_token(data: dict) -> str:
    to_encode = data.copy()
    print(f"to_encode => {to_encode}")
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.REFRESH_TOKEN_EXPIRE_DAYS
    )
    to_encode.update(
        {"iat": datetime.now(timezone.utc), "exp": expire, "type": "refresh"}
    )
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=settings.ALGORITHM)
        return payload
    except JWSError:
        return None
