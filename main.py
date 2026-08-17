from typing import Annotated

from fastapi import FastAPI

from core.db import DbDep, get_db
from models.pydantic.users import UserCreate, UserRead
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


@app.get("/users", response_model=list[UserRead])
async def get_users(name: str, db: DbDep):
    return db.query(User).where(User.display_name.contains(name)).all()
