from fastapi import APIRouter
from services import category_service
from typing import List
from table_schemas.category_schemas import CategoryRespons, CategoryCreate, CategoryUpdate

router = APIRouter(prefix="/category")


@router.post("/", response_model=CategoryRespons)
def add_category(category: CategoryCreate):
    return category_service.add_category(category)


@router.get("/", response_model=List[CategoryRespons])
def get_all_category():
    return category_service.get_all_categories()


@router.get("/{category_id}", response_model=CategoryRespons)
def get_one_category(category_id: int):
    return category_service.get_one_category(category_id)


@router.delete("/{category_id}", response_model=CategoryRespons)
def delete_category(category_id: int):
    return category_service.delete_category(category_id)


@router.put("/{category_id}", response_model=CategoryRespons)
def update_category(category_id: int, category: CategoryUpdate):
    return category_service.update_category(category_id, category)