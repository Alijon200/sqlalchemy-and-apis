import datetime

from pydantic import BaseModel

class CategoryBase(BaseModel):
    nomi: str


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    pass

class CategoryRespons(CategoryCreate):
    id: int
    created_at: datetime.datetime