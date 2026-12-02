from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from orders import repository
from orders.schemas import OrderCreate, OrderUpdate
from orders.models import Order

class UserNotFoundError(Exception):
    pass

class DuplicateOrderNumberError(Exception):
    pass


async def create_order(db: Session, data: OrderCreate) -> Order:
    user = await repository.get_user_by_id(db, data.user_id)

    if user is None:
        raise UserNotFoundError("User not found")

    try:
        return await repository.create_order(db, data)
    except IntegrityError as exc:
        await db.rollback()
        raise DuplicateOrderNumberError(
            "An order with this order number already exists."
        ) from exc


async def get_order_by_id(db: Session, order_id: int) -> Order | None:
    return await repository.get_order_by_id(db, order_id)


async def get_all_orders(db: Session) -> list[Order]:
    return await repository.get_all_orders(db)


async def get_orders_by_user(db: Session, user_id: int) -> list[Order]:
    return await repository.get_orders_by_user(db, user_id)


async def update_order(db: Session, order_id: int, data: OrderUpdate) -> Order | None:
    user = await repository.get_user_by_id(db, data.user_id)

    if user is None:
        raise UserNotFoundError("User not found")

    try:
        return await repository.update_order(db, order_id, data)
    except IntegrityError as exc:
        await db.rollback()
        raise DuplicateOrderNumberError(
            "An order with this order number already exists."
        ) from exc

async def delete_order(db: Session, order_id: int) -> bool:
    return await repository.delete_order(db, order_id)