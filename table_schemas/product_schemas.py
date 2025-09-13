import datetime

from pydantic import BaseModel


class ProductBase(BaseModel):
    nomi: str
    narxi: float
    image_url: str | None
    category_id: int


class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    pass


class ProductRespons(ProductBase):
    id: int
    created_at: datetime.datetime