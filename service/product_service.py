from uuid import UUID

from sqlalchemy.orm import Session

from core.response import error_response, success_response
from models.product_model import product_model
from schemas.product_schema import ProductResponse, product_schemas


def store_product(new_product: product_schemas, db: Session):
    try:
        product_exists = (
            db.query(product_model)
            .filter(product_model.product_name == new_product.product_name)
            .first()
        )

        if product_exists:
            return error_response(message="product Already exists")

        add_product = product_model(
            product_name=new_product.product_name,
            product_price=new_product.product_price,
            product_category=new_product.product_category,
            product_description=new_product.product_description,
        )

        db.add(add_product)
        db.commit()
        db.refresh(add_product)

        return success_response(message="product added successfully", data=add_product)
    except Exception as e:
        db.rollback()
        return error_response(message=set(e))


def all_products(db: Session):
    products = db.query(product_model).all()

    if not products:
        return error_response(message="No products found!", data=[])

    # return success_response(
    #     message="prodcuts found",
    #     data=[
    #         {
    #             "id": p.id,
    #             "product_name": p.product_name,
    #             "product_price": p.product_price,
    #             "product_category": p.product_category,
    #             "product_description": p.product_description,
    #         }
    #         for p in products
    #     ],
    # )

    return success_response(
        message="Products found",
        data=[ProductResponse.model_validate(p).model_dump() for p in products],
    )


def search_product(search: str, db: Session):
    try:
        search_items = (
            db.query(product_model)
            .filter(product_model.product_name.ilike(f"%{search}%"))
            .all()
        )

        if not search_items:
            return error_response(message="No Products found")

        data = []
        for p in search_items:
            validate = ProductResponse.model_validate(p)
            dict_data = validate.model_dump()
            data.append(dict_data)

        return success_response(message="Found", data=data)

    except Exception as e:
        return error_response(message=str(e))
