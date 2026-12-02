
from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from auth.schemas import RegisterRequest, TokenResponse, UserResponse
from auth.service import AuthService
from database.database import get_db

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register(
    data: RegisterRequest,
    db: AsyncSession = Depends(get_db),
):
    service = AuthService(db)

    return await service.register(
        name=data.name,
        age=data.age,
        email=str(data.email).lower(),
        password=data.password,
    )


@router.post("/login", response_model=TokenResponse)
async def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):
    service = AuthService(db)

    token = await service.login(
        email=form.username,
        password=form.password,
    )

    return {
        "access_token": token,
        "token_type": "bearer",
    }
