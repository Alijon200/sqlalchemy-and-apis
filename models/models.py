import datetime
from sqlalchemy import Integer, String, DateTime, func, Double, Column, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, declarative_mixin, relationship

from db.base import Base

@declarative_mixin
class PrimaryKeyMixin:

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement= True)


@declarative_mixin
class TimestampMixin:
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, server_default=func.now())

from sqlalchemy import inspect
from sqlalchemy.orm import declarative_mixin

@declarative_mixin
class ReprMixin:
    def __repr__(self):
        mapper = inspect(self.__class__)   # modelning columnlarini oladi
        attrs = []
        for column in mapper.columns:
            value = getattr(self, column.name)
            attrs.append(f"{column.name}={value!r}")
        return f"<{self.__class__.__name__}({', '.join(attrs)})>"


class Categories(Base, PrimaryKeyMixin, TimestampMixin, ReprMixin):
    __tablename__ = "categories"

    nomi: Mapped[int] = mapped_column(String(100))

    products = relationship("Products", back_populates="category")




class Products(Base, PrimaryKeyMixin, TimestampMixin, ReprMixin):
    __tablename__ = "products"
    nomi: Mapped[str] = mapped_column(String(100))
    narxi: Mapped[float] = mapped_column(Double)
    image_url: Mapped[str] = mapped_column(String)
    category_id = Column(Integer, ForeignKey("categories.id"))

    category = relationship("Categories", back_populates="products")

