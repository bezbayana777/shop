import os
from typing import Annotated

from fastapi import Depends
from sqlalchemy import text
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_async_engine(DATABASE_URL)

async_session = async_sessionmaker(engine, expire_on_commit=False)



async def get_db():
    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            await session.rollback()
            raise
        finally:
            await session.close()
#
# async def create_tables():
#     async with engine.begin() as conn:
#         # await conn.run_sync(Base.metadata.drop_all)
#         await conn.run_sync(Base.metadata.create_all)


async def db():
    async with engine.begin() as conn:
        query = 'select 1'
        result = await conn.execute(text(query))
        print(result.scalars().first())
        print("Connection is normal")

class Base(DeclarativeBase):
    pass

SessionDep = Annotated[AsyncSession, Depends(get_db)]