from datetime import datetime

from models.base import Base
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column


class Task(Base):
    __tablename__ = 'tasks'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    deadline: Mapped[datetime | None]
    user_id: Mapped[int | None] = mapped_column(ForeignKey('users.id'))
    category_id: Mapped[int | None] = mapped_column(ForeignKey('categories.id'))
    priority: Mapped[str] = mapped_column(String(6), nullable=False, default='low')
    is_closed: Mapped[bool] = mapped_column(nullable=False, default=False)
