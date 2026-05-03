from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database.connection import Base, get_db
from schemas.product_schema import ProductResponse, product_schemas
from service.product_service import all_products, search_product, store_product

product_route = APIRouter(
    prefix="/api/product",
    tags=["product"],
    # dependencies=[Depends(get_current_user)]
)


@product_route.post("/create_product")
def create_product(product: product_schemas, db: Session = Depends(get_db)):
    return store_product(product, db)


@product_route.get("/get_products")
def get_products(db: Session = Depends(get_db)):
    return all_products(db)


@product_route.get("/search")
def product_search(pro_name: str, db: Session = Depends(get_db)):
    return search_product(pro_name, db)
