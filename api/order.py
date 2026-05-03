from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.response import StandardResponse
from database.connection import get_db
from schemas.order_schema import OrderCreate
from service.order_service import OrderResponse, create_orders

order_router = APIRouter(prefix="/api/v1/order", tags=["order"])


@order_router.post(
    "/create/{user_id}", response_model=StandardResponse[OrderResponse], status_code=201
)
def create_order(user_id: UUID, data: OrderCreate, db: Session = Depends(get_db)):
    return create_orders(user_id, data, db)
