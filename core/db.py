from collections.abc import Generator
from typing import Annotated, Any

from fastapi import Depends
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from supabase import Client, create_client

from core.config import settings

engine = create_engine(settings.database_url, echo=True)


def get_db() -> Generator[Session, None, None]:
    with Session(engine, autoflush=False, expire_on_commit=False) as db:
        yield db


def get_storage() -> Client:
    return create_client(settings.supabase_url, settings.supabase_key).storage


DbDep = Annotated[Session, Depends(get_db)]
StorageDep = Annotated[Any, Depends(get_storage)]
