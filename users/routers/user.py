

from fastapi import APIRouter, HTTPException
from starlette import status

from users.services.user_service import UserService
from users.schemas.user import UserCreate, UserLogin

from database import SessionDep

user_router = APIRouter()

@user_router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(new_user_data: UserCreate, session: SessionDep):
    new_user = await UserService.create_user(new_user_data, session)
    return new_user

@user_router.post("/login")
async def login(user_data: UserLogin, session: SessionDep):
    user = await UserService.verify_user(user_data, session)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user