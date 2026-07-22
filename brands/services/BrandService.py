from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from brands.models.Brand import Brand


class BrandService:
    @staticmethod
    async def get_all_brands(session: AsyncSession):
        query = select(Brand)
        res = await session.execute(query)
        return res.scalars().all()

    @staticmethod
    async def get_brand_by_id(brand_id: int, session: AsyncSession):
        query = select(Brand).where(Brand.brand_id == brand_id)
        res = await session.execute(query)
        return res.scalars().first()
