from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


class ArtworksBase(BaseModel):
    pass


class ArtworksCreate(ArtworksBase):
    pass


class ArtworksRead(ArtworksBase):
    user_id: UUID
    art_id: UUID
    loc: str
    title: str
    created_at: datetime
    photo_path: str | None = None

    model_config = ConfigDict(from_attributes=True)
