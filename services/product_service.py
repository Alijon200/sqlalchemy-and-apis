from table_schemas.product_schemas import ProductCreate, ProductUpdate
from repo import product_repo

def add_product(product_data: ProductCreate):
    return product_repo.add_product(product_data)


def get_one_product(product_id: int):
    return product_repo.get_one_product(product_id)


def get_all_products():
    return product_repo.get_all_product()


def delete_product(product_id: int):
    return product_repo.delete_product(product_id)


def update_product(product_id: int, product_data: ProductUpdate):
    return product_repo.update_product(product_id, product_data)