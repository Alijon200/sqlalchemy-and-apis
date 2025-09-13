from fastapi import HTTPException

from db.base import Session
from table_schemas.category_schemas import CategoryCreate, CategoryUpdate
from models.models import Categories


def add_category(category: CategoryCreate):
    with Session() as session:
        category = Categories(nomi = category.nomi)
        session.add(category)
        session.commit()
        session.refresh(category)

        return category


def get_all_categories():
    with Session() as session:
        categories = session.query(Categories).all()

        return categories


def get_one_category(category_id: int):
    with Session() as session:
        category = session.query(Categories).filter_by(id = category_id).first()

        if not category:
            raise HTTPException(404, f"This id {category_id} category not found")

        return category


def delete_category(category_id: int):
    with Session() as session:
        category = session.query(Categories).filter_by(id = category_id).first()

        if not category:
            raise HTTPException(404, f"This id {category_id} category not found")

        session.delete(category)
        session.commit()

        return category


def update_category(category_id, category_data: CategoryUpdate):
    with Session() as session:
        category = session.query(Categories).filter_by(id = category_id).first()

        if not category:
            raise HTTPException(404, f"This id {category_id} category not found")

        category.nomi = category_data.nomi
        session.commit()
        session.refresh(category)

        return category



