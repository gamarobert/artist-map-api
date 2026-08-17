from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


class ArtworksBase(BaseModel):
    user_id: UUID
    title: str
    loc: str
    photo_path: str | None = None


class ArtworksCreate(ArtworksBase):
    pass
    model_config = ConfigDict(from_attributes=True)


class ArtworksRead(ArtworksBase):
    art_id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
