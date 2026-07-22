from fastapi import APIRouter, HTTPException

from brands.services.BrandService import BrandService
from database import SessionDep

brands_router = APIRouter()

@brands_router.get('/')
async def get_brands(session: SessionDep):
    brands = await BrandService.get_all_brands(session)
    return {"brands": brands}

@brands_router.get('/{brand_id}')
async def get_brand_by_id(brand_id: int, session: SessionDep):
    brand = await BrandService.get_brand_by_id(brand_id, session)
    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")
    return {"brand": brand}
