from datetime import datetime
from uuid import UUID, uuid4

from geoalchemy2 import Geography
from geoalchemy2.elements import WKBElement
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.sqlalchemy.base import Base


class Artworks(Base):
    __tablename__ = "artworks"
    art_id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.user_id"))
    title: Mapped[str]
    loc: Mapped[WKBElement] = mapped_column(Geography(geometry_type="POINT", srid=4326))
    photo_path: Mapped[str | None]
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)

    user: Mapped["User"] = relationship(back_populates="artworks")
