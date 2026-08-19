from datetime import datetime
from typing import Annotated, Any
from uuid import UUID, uuid4

from geoalchemy2.elements import WKBElement
from geoalchemy2.shape import to_shape
from pydantic import BaseModel, BeforeValidator, ConfigDict, Field


def convert_loc(value: Any) -> Any:
    if isinstance(value, WKBElement):
        point = to_shape(value)
        return f"POINT({point.x} {point.y})"
    return value


class ArtworksBase(BaseModel):
    title: str
    pass


class ArtworksCreate(ArtworksBase):
    pass


class ArtworksRead(ArtworksBase):
    user_id: UUID
    art_id: UUID
    loc: Annotated[str, BeforeValidator(convert_loc)]
    title: str
    created_at: datetime
    photo_path: str | None = None

    model_config = ConfigDict(from_attributes=True)
