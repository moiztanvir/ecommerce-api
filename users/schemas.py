from pydantic import BaseModel, Field, field_validator, field_serializer, ConfigDict 
from datetime import datetime
from typing import Annotated
import warnings

warnings.filterwarnings(
    "ignore",
    category=UserWarning,
)


# Input schema: validates incoming data
class UserCreate(BaseModel):
    name : Annotated[str, Field(min_length=3, max_length=100)]
    email: str | None = Field(default=None, max_length=255)
    age : Annotated[int, Field(ge=18)]
    # name: str
    # age: int = Field(ge=18)

    # @field_validator("name")
    # @classmethod
    # def validate_name(cls, value):
    #     value = value.strip()

    #     if len(value) < 3:
    #         raise ValueError(
    #             "Name must contain at least 3 characters"
    #         )

    #     return value


# Output schema: converts ORM objects into API-ready data
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str | None
    age: int
    created_at: datetime

    @field_serializer("created_at")
    def serialize_date(self, value):
        return value.strftime("%d-%m-%Y")

class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=100)
    email: str | None = Field(default=None, max_length=255)
    age: int | None = Field(default=None, ge=18)