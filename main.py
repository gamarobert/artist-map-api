import io
from pathlib import Path
from typing import Annotated
from uuid import UUID, uuid4

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from PIL import Image
from supabase import Client, create_client

from core.config import settings
from core.db import DbDep, get_db
from models.pydantic.artworks import ArtworksCreate, ArtworksRead
from models.pydantic.users import UserCreate, UserRead
from models.sqlalchemy.artworks import Artworks
from models.sqlalchemy.users import User

app = FastAPI()


@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.post("/users", response_model=UserRead)
async def create_user(user: UserCreate, db: DbDep):
    new_user = User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.get("/users/{username}", response_model=UserRead)
async def get_user(username: str, db: DbDep):
    user = db.query(User).where(User.username == username).first()

    if not user:
        raise HTTPException(
            status_code=404, detail=f"{username} is not a valid username."
        )

    return user


@app.get("/users/artworks", response_model=list[ArtworksRead])
async def get_user_artworks(user_id: str, db: DbDep):
    user = db.get(User, user_id)

    if not user:
        raise HTTPException(
            status_code=404, detail=f"{username} is not a valid username."
        )

    return user.artworks


@app.post("/users/{user_id}/artworks", response_model=ArtworksRead)
async def add_artwork(
    user_id: UUID,
    db: DbDep,
    title: str = Form(),
    lat: float = Form(),
    lng: float = Form(),
    file: UploadFile = File(),
):
    ALLOWED_EXTENSION = {".jpg", ".jpeg", ".png"}
    supabase = create_client(settings.supabase_url, settings.supabase_key)

    extension = Path(file.filename).suffix if file.filename else ""

    if extension not in ALLOWED_EXTENSION:
        raise HTTPException(status_code=400, detail="File is unsupported.")

    file_content = await file.read()
    file_path = f"{uuid4()}.{extension}"

    supabase.storage.from_("artworks").upload(
        path=file_path,
        file=file_content,
        file_options={"content-type": file.content_type},
    )

    try:
        Image.open(io.BytesIO(file_content)).verify()
    except Exception:
        raise HTTPException(status_code=400, detail="File is not a valid image.")
    loc = f"POINT({lng} {lat})"

    new_artwork = Artworks(title=title, user_id=user_id, loc=loc, photo_path=file_path)
    db.add(new_artwork)
    db.commit()
    db.refresh(new_artwork)
    return new_artwork
