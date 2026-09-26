import io
from pathlib import Path
from typing import Annotated
from uuid import UUID, uuid4

from fastapi import (
    APIRouter,
    FastAPI,
    File,
    Form,
    HTTPException,
    Query,
    Request,
    UploadFile,
)
from PIL import Image
from sqlalchemy import func, select

from core.db import DbDep, StorageDep
from models.pydantic.artworks import ArtworksCreate, ArtworksRead
from models.pydantic.common import Page
from models.pydantic.users import UserCreate, UserRead
from models.sqlalchemy.artworks import Artworks
from models.sqlalchemy.users import User

try:
    from icecream import ic
except ImportError:
    ic = lambda *a: None if not a else (a[0] if len(a) == 1 else a)


router = APIRouter()


@router.post("/users", response_model=UserRead)
async def create_user(user: UserCreate, db: DbDep):
    new_user = User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get("/users/{username}", response_model=UserRead)
async def get_user(username: str, db: DbDep):
    user = db.query(User).where(User.username == username).first()

    if not user:
        raise HTTPException(
            status_code=404, detail=f"{username} is not a valid username."
        )

    return user


@router.get("/users/{user_id}/artworks", response_model=Page[ArtworksRead])
async def get_user_artworks(
    user_id: UUID,
    db: DbDep,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
):
    user = db.get(User, user_id)

    if not user:
        raise HTTPException(status_code=404, detail=f"User was not found.")

    artworks = select(Artworks).where(Artworks.user_id == user_id)
    total = db.scalar(select(func.count()).select_from(artworks))
    items = db.scalars(
        artworks.order_by(Artworks.created_at.desc(), Artworks.art_id.desc())
        .limit(limit)
        .offset(offset)
    ).all()

    return Page(items=items, total=total, limit=limit, offset=offset)


@router.post("/users/{user_id}/artworks", response_model=ArtworksRead)
async def add_artwork(
    user_id: UUID,
    db: DbDep,
    storage: StorageDep,
    title: str = Form(),
    lat: float = Form(),
    lng: float = Form(),
    file: UploadFile = File(),
):
    ALLOWED_EXTENSION = {".jpg", ".jpeg", ".png"}
    extension = Path(file.filename).suffix if file.filename else ""

    if extension not in ALLOWED_EXTENSION:
        raise HTTPException(status_code=400, detail="File is unsupported.")

    file_content = await file.read()
    file_path = f"{uuid4()}{extension}"

    try:
        Image.open(io.BytesIO(file_content)).verify()
    except Exception:
        raise HTTPException(status_code=400, detail="File is not a valid image.")

    storage.from_("artworks").upload(
        path=file_path,
        file=file_content,
        file_options={"content-type": file.content_type},
    )

    loc = f"POINT({lng} {lat})"
    new_artwork = Artworks(title=title, user_id=user_id, loc=loc, photo_path=file_path)

    try:
        db.add(new_artwork)
        db.commit()
        db.refresh(new_artwork)
        return new_artwork
    except Exception:
        db.rollback()
        storage.from_("artworks").remove([file_path])
        raise
