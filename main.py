from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Response, status
from slowapi.errors import RateLimitExceeded
from sqlalchemy import text

import models.address
import models.order
import models.product_model  # ✅ filename is product_model.py
import models.profile  # ✅ filename is profile.py — NOT profile_model!
# main.py
# main.py
import models.user  # ✅ filename is user.py
from api.order import order_router
from api.product import product_route
from api.user import user_router
from core.config import settings
from core.exceptions import (AppException, RequestValidationError,
                             app_exception_handler,
                             rate_limit_exceeded_handler,
                             validation_exception_handler)
from core.limiter import limiter  # ✅ import from core/limiter.py
from core.logger import get_logger
from database.connection import engine, init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        init_db()
        print(f"🚀 DB Connected Successfully")
        print(f"🚀 Running in {settings.ENV.upper()} mode")
    except Exception as e:
        print("DB Connection Failed:", e)
        raise RuntimeError("Database connection failed")  # 🔥 stop app

    yield

    print(f"App shutting down")


logger = get_logger(__name__)

app = FastAPI(
    title="user-managemnt",
    description="A sample API built with FastAPI",
    version="1.0.0",
    lifespan=lifespan,
)

app.state.limiter = limiter

# ─── Start Register Exception Handlers ────────────────────────
app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(RateLimitExceeded, rate_limit_exceeded_handler)


# ─── End Register Exception Handlers ────────────────────────

app.include_router(user_router)
app.include_router(product_route)
app.include_router(order_router)


@app.get("/")
def read_root():
    return {"message": "Welcome bhairab"}


@app.get("/helth")
def helth():
    return {"status": "helth"}
