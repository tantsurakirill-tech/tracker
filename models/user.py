from models.base import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column


class User(Base):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=True)
    experience: Mapped[int] = mapped_column( nullable=True)
    is_blocked: Mapped[bool] = mapped_column(nullable=False, default=False)
