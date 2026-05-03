from uuid import UUID

from sqlalchemy.orm import Session

from core.exceptions import AppException
from core.response import StandardResponse, success_response
from models.order import order_model, order_product_table
from models.product_model import product_model
from models.user import user_model
from schemas.order_schema import OrderCreate, OrderResponse


def create_orders(user_id: UUID, data: OrderCreate, db: Session):
    user = db.query(user_model).filter(user_model.id == user_id).first()

    if not user:
        raise AppException(404, "User not found")

    products = (
        db.query(product_model).filter(product_model.id.in_(data.product_ids)).all()
    )

    if not products:
        raise AppException(404, "No product found")

    total_product_price = sum(float(p.product_price) for p in products)

    new_order = order_model(
        total=total_product_price, status="pending", user_id=user_id
    )

    # ✅ Add products — SQLAlchemy handles junction table!
    new_order.products = products

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return StandardResponse(
        success=True,
        message="Order created successfully",
        data=OrderResponse.model_validate(new_order).model_dump(),
    )
