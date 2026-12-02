from sqlalchemy import select
from sqlalchemy.orm import Session
from users.models import User
from users.schemas import UserCreate, UserUpdate
from sqlalchemy.ext.asyncio import AsyncSession

async def create_user(db: AsyncSession, user_data: UserCreate) -> User:
    db_user = User(
        name=user_data.name,
        email=user_data.email,
        age=user_data.age,
    )

    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)

    return db_user

async def get_all_users(db: AsyncSession) -> list[User]:
    statement = select(User).order_by(User.id)
    result = await db.scalars(statement)

    return list(result.all())

async def get_user_by_id(db: AsyncSession, user_id: int) -> User | None:
    return await db.get(User, user_id)

async def update_user(db: AsyncSession, user_id: int, user_data: UserUpdate) -> User | None:
    db_user = await db.get(User, user_id)     

    if db_user is None:
        raise ValueError("User not found")

    db_user.name = user_data.name
    db_user.email = user_data.email
    db_user.age = user_data.age
    await db.commit()
    await db.refresh(db_user)

    return db_user

async def delete_user(db: AsyncSession, user_id: int) -> bool:
    db_user = await db.get(User, user_id)     

    if db_user is None:
        raise ValueError("User not found")

    db.delete(db_user)
    await db.commit()
    await db.refresh(db_user)

    return True

