from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, Response, status
from orders.models import Order
from users.models import User
from orders.schemas import OrderCreate, OrderUpdate
from sqlalchemy.ext.asyncio import AsyncSession

async def create_order(db: AsyncSession, data: OrderCreate) -> Order:
    order = Order(
        user_id=data.user_id,
        order_number=data.order_number,
        amount=data.amount,
    )

    db.add(order)
    await db.commit()
    await db.refresh(order)

    return order


async def get_order_by_id(db: AsyncSession, order_id: int) -> Order | None:
    return await db.get(Order, order_id)

async def get_all_orders(db: AsyncSession) -> list[Order]:
    statement = select(Order).order_by(Order.id)
    result = await db.scalars(statement)

    return list(result.all())

async def get_orders_by_user(db: AsyncSession, user_id: int) -> list[Order]:
    statement = (
        select(Order)
        .where(Order.user_id == user_id)
        .order_by(Order.id)
    )
    result = await db.scalars(statement)
    return list(result.all())

async def get_user_by_id(db: AsyncSession, user_id: int) -> User | None:
    return await db.get(User, user_id)


async def update_order(db: AsyncSession, order_id: int, data: OrderUpdate) -> Order | None:
    order = await db.get(Order, order_id)
    if not order:
        return None

    order.user_id = data.user_id
    order.order_number = data.order_number
    order.amount = data.amount

    await db.commit()
    await db.refresh(order)

    return order

async def delete_order(db: AsyncSession, order_id: int) -> bool:
    order = await db.get(Order, order_id)

    if order is None:
        return False
    
    db.delete(order)
    await db.commit()

    return True