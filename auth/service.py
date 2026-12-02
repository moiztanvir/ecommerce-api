
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from auth.repository import AuthRepository
from core.security import (
    create_access_token,
    hash_password,
    verify_password,
)


class AuthService:
    def __init__(self, db: AsyncSession):
        self.repository = AuthRepository(db)

    async def register(
        self,
        *,
        name: str,
        age: int,
        email: str,
        password: str,
    ):
        email = email.strip().lower()

        existing_user = await self.repository.get_by_email(email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email is already registered",
            )

        hashed_password = hash_password(password)

        try:
            return await self.repository.create_user(
                name=name,
                age=age,
                email=email,
                password_hash=hashed_password,
            )
        except Exception:
            # A production application should handle database errors
            # specifically and roll back failed transactions.
            raise

    async def login(self, *, email: str, password: str) -> str:
        email = email.strip().lower()
        user = await self.repository.get_by_email(email)

        if (
            user is None
            or user.password_hash is None
            or not verify_password(password, user.password_hash)
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        return create_access_token(user.id)
