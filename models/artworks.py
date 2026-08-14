from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base


class Artworks(Base):
    __tablename__ = "artworks"
    art_id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    u_id: Mapped[UUID] = mapped_column(ForeignKey("users.user_id"))

    user: Mapped["User"] = relationship(back_populates="artworks")
