
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RegisterRequest(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    age: int = Field(ge=18)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    age: int
    email: EmailStr | None


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
