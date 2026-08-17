from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.sqlalchemy.artworks import Artworks
from models.sqlalchemy.base import Base


class User(Base):
    __tablename__ = "users"
    user_id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    email: Mapped[str] = mapped_column(unique=True)
    username: Mapped[str] = mapped_column(unique=True)
    display_name: Mapped[str]
    bio: Mapped[str | None]
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)

    artworks: Mapped[list["Artworks"]] = relationship(back_populates="user")
