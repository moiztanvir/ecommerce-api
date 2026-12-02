from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, DateTime, UniqueConstraint
from database.base import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "identity"

    UniqueConstraint("name", name="uq_identity_name")

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    name: Mapped[str] = mapped_column(String(100), nullable=False)
        # Existing columns...
    email: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )
    
    password_hash: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )
    
    # 1. Simple validation: built-in constraint
    age: Mapped[int] = mapped_column(Integer, nullable=False)

    # Field used to demonstrate custom serialization
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=False)

    orders: Mapped[list["Order"]] = relationship(
        "Order",
        back_populates="user",
    )



