from table_schemas.category_schemas import CategoryCreate, CategoryUpdate
from repo import category_repo

def add_category(category: CategoryCreate):
    return category_repo.add_category(category)



def get_one_category(category_id: int):
    return category_repo.get_one_category(category_id)



def get_all_categories():
    return category_repo.get_all_categories()



def delete_category(category_id: int):
    return category_repo.delete_category(category_id)



def update_category(category_id: int, category: CategoryUpdate):
    return category_repo.update_category(category_id, category)