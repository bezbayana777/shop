from datetime import datetime
from typing import List

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Style(Base):
    __tablename__ = 'styles'

    style_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()

class Product(Base):
    __tablename__ = 'products'

    product_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    price: Mapped[float] = mapped_column()
    description: Mapped[str] = mapped_column()
    style_id: Mapped[int] = mapped_column(ForeignKey('styles.style_id'))
    brand_id: Mapped[int] = mapped_column(ForeignKey('brands.brand_id'))
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)

    images: Mapped[List["ProductImage"]] = relationship(lazy="selectin")


class Color(Base):
    __tablename__ = 'colors'

    color_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()

class ProductImage(Base):
    __tablename__ = 'products_images'

    image_id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey('products.product_id'))
    color_id: Mapped[int] = mapped_column(ForeignKey('colors.color_id'))
    image_url: Mapped[str] = mapped_column()
    is_main: Mapped[bool] = mapped_column(default=False)