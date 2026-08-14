from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


class UserCreate(BaseModel):
    email: str
    username: str
    display_name: str
    bio: str | None = None

    model_config = ConfigDict(from_attributes=True)


class UserRead(BaseModel):
    user_id: UUID
    email: str
    username: str
    display_name: str
    bio: str | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
