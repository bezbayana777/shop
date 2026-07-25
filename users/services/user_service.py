from fastapi import HTTPException
from pwdlib import PasswordHash
from pwdlib.hashers.bcrypt import BcryptHasher
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from users.auth import auth
from users.models.user import User
from users.schemas.user import UserCreate, UserLogin


password_hash = PasswordHash((BcryptHasher(),))


class UserService:
    @staticmethod
    async def create_user(new_user_data: UserCreate, session: AsyncSession):
        user_dict = new_user_data.model_dump()
        user = await UserService.get_user_by_email(user_dict["email"], session)
        if user:
            raise HTTPException(status_code=400, detail="User already exists")
        user_dict["password"] = password_hash.hash(user_dict["password"])
        db_user = User(**user_dict)
        session.add(db_user)
        await session.commit()
        await session.refresh(db_user)
        token = auth.create_access_token(uid=str(db_user.user_id))
        return {
            "user": db_user,
            "access_token": token,
            "token_type": "bearer"
        }

    @staticmethod
    async def get_user_by_email(email: str, session: AsyncSession):
        query = select(User).where(User.email == email)
        res = await session.execute(query)
        return res.scalars().first()

    @staticmethod
    async def verify_user(user_data: UserLogin, session: AsyncSession):
        query = select(User).where(User.email == user_data.email)
        res = await session.execute(query)
        user = res.scalars().first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        is_pwd_correct = password_hash.verify(user_data.password, user.password)
        if is_pwd_correct:
            return user
        return {"msg": "Wrong password"}
