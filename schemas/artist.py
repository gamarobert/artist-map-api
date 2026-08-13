from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


class ArtistCreate(BaseModel):
    email: str
    username: str
    display_name: str
    bio: str | None = None

    model_config = ConfigDict(from_attributes=True)


class ArtistRead(BaseModel):
    u_id: UUID
    email: str
    username: str
    display_name: str
    bio: str | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
