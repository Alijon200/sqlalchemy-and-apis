from fastapi import APIRouter
from services import product_service
from table_schemas.product_schemas import ProductCreate, ProductRespons, ProductUpdate
from typing import List

router = APIRouter(prefix="/product")


@router.post("/", response_model=ProductRespons)
def add_product(product: ProductCreate):
    return product_service.add_product(product)


@router.get("/", response_model=List[ProductRespons])
def get_all_products():
    return product_service.get_all_products()



@router.get("/{product_id}", response_model=ProductRespons)
def get_one_product(product_id: int):
    return product_service.get_one_product(product_id)


@router.delete("/{product_id}", response_model=ProductRespons)
def delete_product(product_id: int):
    return product_service.delete_product(product_id)


@router.put("/{product_id}", response_model=ProductRespons)
def update_product(product_id: int, product: ProductUpdate):
    return product_service.update_product(product_id, product)