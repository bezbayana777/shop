from datetime import datetime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Style(Base):
    __tablename__ = 'styles'

    style_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()


class Brand(Base):
    __tablename__ = 'brands'

    brand_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    country: Mapped[str] = mapped_column()
    founder: Mapped[str] = mapped_column()


class Product(Base):
    __tablename__ = 'products'

    product_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    price: Mapped[float] = mapped_column()
    description: Mapped[str] = mapped_column()
    style_id: Mapped[int] = mapped_column(ForeignKey('styles.style_id'))
    brand_id: Mapped[int] = mapped_column(ForeignKey('brands.brand_id'))
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)
