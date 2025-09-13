from fastapi import HTTPException

from db.base import Session
from table_schemas.product_schemas import ProductCreate, ProductUpdate
from models.models import Products

def add_product(product: ProductCreate):
    with Session() as session:
        product = Products(** product.model_dump())
        session.add(product)
        session.commit()
        session.refresh(product)

        return product


def get_one_product(product_id: int):
    with Session() as session:
        product = session.query(Products).filter_by(id = product_id).first()

        if not product:
            raise HTTPException(404, f"This id {product_id} not found")

        return product

def get_all_product():
    with Session() as session:
        products = session.query(Products).all()

        return products


def delete_product(product_id: int):
    with Session() as session:
        product = session.query(Products).filter_by(id = product_id).first()

        if not product:
            raise HTTPException(404, f"This id {product_id} not found")

        session.delete(product)
        session.commit()

        return product


def update_product(product_id: int, product_data: ProductUpdate):
    with Session() as session:
        product = session.query(Products).filter_by(id = product_id).first()

        if not product:
            raise HTTPException(404, f"This id {product_id} not found")

        product.nomi = product_data.nomi
        product.narxi = product_data.narxi
        product.image_url= product_data.image_url
        product.category_id = product_data.category_id

        session.commit()
        session.refresh(product)

        return product
