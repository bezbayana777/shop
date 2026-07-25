from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from products.models.Product import Product


class ProductService:

    @staticmethod
    async def get_all_products(session: AsyncSession, limit: int = 10, offset: int = 0):
        query = select(Product).limit(limit).offset(offset)
        res = await session.execute(query)
        return res.scalars().all()

    @staticmethod
    async def get_product_by_id(product_id: int, session: AsyncSession):
        query = select(Product).where(Product.product_id == product_id)
        res = await session.execute(query)
        return res.first()