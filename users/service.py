from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from users.models import User
import users.repository as identity_repository
from users.schemas import UserCreate, UserUpdate


class DuplicateUserError(Exception):
    pass


async def create_user(db: Session, user_data: UserCreate) -> User:
    try:
        return await identity_repository.create_user(db, user_data)
    except IntegrityError as exc:
        db.rollback()
        raise DuplicateUserError(
            "A user with this name already exists."
        ) from exc


async def get_all_users(db: Session) -> list[User]:
    return await identity_repository.get_all_users(db)


async def get_user_by_id(db: Session, user_id: int) -> User | None:
    return await identity_repository.get_user_by_id(db, user_id)

async def update_user(db: Session, user_id: int, user_data: UserUpdate) -> User | None:
    return await identity_repository.update_user(db, user_id, user_data)

async def delete_user(db: Session, user_id: int) -> bool:
    return await identity_repository.delete_user(db, user_id)