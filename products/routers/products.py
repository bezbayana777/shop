from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db, SessionDep
from products.services.ProductService import ProductService
from products.schemas.products import PaginationParams

products_router = APIRouter()

@products_router.get('/')
async def get_products(session: SessionDep, pagination: PaginationParams = Depends()):
    products = await ProductService.get_all_products(session, limit=pagination.size, offset=pagination.offset)
    return products

@products_router.get('/{product_id}')
async def get_product(product_id: int, session: SessionDep):
    product = await ProductService.get_product_by_id(product_id, session)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
