from contextlib import asynccontextmanager
from fastapi import FastAPI
from database.base import Base
from database.database import engine

from users.models import User
from orders.models import Order

from auth.router import router as auth_router
from users.router import router as users_router
from orders.router import router as orders_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create missing tables for this learning project.
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()


app = FastAPI(
    title="Users and Orders API",
    lifespan=lifespan,
)


app.include_router(auth_router)
app.include_router(users_router)
app.include_router(orders_router)


@app.get("/")
async def home():
    return {"message": "Users and Orders API is running"}