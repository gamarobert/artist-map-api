from uuid import UUID, uuid4

from geoalchemy2 import Geography
from pydantic import BaseModel, Field
from sqlalchemy import Column


class Artworks(BaseModel):
    art_id: uuid4.UUID = Field(default_factory=uuid4)
    user_id: UUID
    title: str
    loc: Column = Column(Geography(geometry_type="POINT", srid=4326))
    photo_path: str | None = None
    created_at: datetime
