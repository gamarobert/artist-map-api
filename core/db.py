from collections.abc import Generator
from typing import Annotated

from fastapi import Depends
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from core.config import settings

engine = create_engine(settings.database_url, echo=True)


def get_db() -> Generator[Session, None, None]:
    with Session(engine, autoflush=False, expire_on_commit=False) as db:
        yield db


DbDep = Annotated[Session, Depends(get_db)]
