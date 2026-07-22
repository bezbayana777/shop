from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Brand(Base):
    __tablename__ = 'brands'

    brand_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    country: Mapped[str] = mapped_column()
    founder: Mapped[str] = mapped_column()
