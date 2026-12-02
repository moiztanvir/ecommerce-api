
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from users.models import User


class AuthRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)
        result = await self.db.scalars(statement)
        return result.first()

    async def get_by_id(self, user_id: int) -> User | None:
        return await self.db.get(User, user_id)

    async def create_user(
        self,
        *,
        name: str,
        age: int,
        email: str,
        password_hash: str,
    ) -> User:
        user = User(
            name=name,
            age=age,
            email=email,
            password_hash=password_hash,
        )

        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)

        return user
