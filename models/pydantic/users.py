from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


class UserBase(BaseModel):
    email: str
    username: str
    display_name: str
    bio: str | None = None


class UserCreate(UserBase):
    pass
    model_config = ConfigDict(from_attributes=True)


class UserRead(UserBase):
    user_id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
