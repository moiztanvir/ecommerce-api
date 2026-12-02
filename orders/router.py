from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from database.database import get_db
from orders import service
from orders.schemas import OrderCreate, OrderResponse, OrderUpdate
from orders.service import (
    DuplicateOrderNumberError,
    UserNotFoundError,
)

router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


@router.post(
    "/",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_order(
    data: OrderCreate,
    db: AsyncSession = Depends(get_db),
):
    try:
        return await service.create_order(db, data)

    except UserNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc

    except DuplicateOrderNumberError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc


@router.get("/", response_model=list[OrderResponse])
async def get_all_orders(db: AsyncSession = Depends(get_db)):
    return await service.get_all_orders(db)


@router.get("/{order_id}", response_model=OrderResponse)
async def get_order_by_id(
    order_id: int,
    db: AsyncSession = Depends(get_db),
):
    order = await service.get_order_by_id(db, order_id)

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )

    return order


@router.get(
    "/user/{user_id}",
    response_model=list[OrderResponse],
)
async def get_orders_by_user(
    user_id: int,
    db: AsyncSession = Depends(get_db),
):
    return await service.get_orders_by_user(db, user_id)

@router.put(
    "/{order_id}",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
)
async def update_order(
    data: OrderCreate,
    order_id: int,
    db: AsyncSession = Depends(get_db),
):
    try:
        return await service.update_order(db, order_id, data)

    except UserNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc

    except DuplicateOrderNumberError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc


@router.delete(
    "/{order_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_order(
    order_id: int,
    db: AsyncSession = Depends(get_db),
):
    deleted = await service.delete_order(db, order_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)