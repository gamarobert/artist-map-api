from typing import Annotated

from fastapi import FastAPI

from core.db import DbDep, get_db
from models.artists import Artists
from schemas.artist import ArtistCreate, ArtistRead

app = FastAPI()


@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.post("/artist", response_model=ArtistRead)
async def create_artist(artist: ArtistCreate, db: DbDep):
    new_artist = Artists(**artist.model_dump())
    db.add(new_artist)
    db.commit()
    db.refresh(new_artist)
    return new_artist


@app.get("/artists", response_model=list[ArtistRead])
async def get_artists(name: str, db: DbDep):
    return db.query(Artists).where(Artists.display_name == name).all()
