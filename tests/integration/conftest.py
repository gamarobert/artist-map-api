import os

import pytest
from alembic.config import Config
from sqlalchemy import create_engine
from testcontainers.community.postgres import PostgresContainer

from alembic import command

# postgis:17-3.5
POSTGIS_IMG = "postgis/postgis@sha256:459d028099910f48711bcd9188e0fb8a3e25d2465f28b87755531e8a6c23cb87"


@pytest.fixture(scope="session")
def db_url():
    with PostgresContainer(
        image=POSTGIS_IMG,
        driver="psycopg",
    ) as postgres:
        psql_url = postgres.get_connection_url()
        yield psql_url


@pytest.fixture(scope="session")
def schema(db_url):
    config = Config(toml_file="pyproject.toml")

    os.environ["TEST_DATABASE_URL"] = db_url
    try:
        command.upgrade(config, "head")
    finally:
        os.environ.pop("TEST_DATABASE_URL", None)


@pytest.fixture(scope="session")
def engine(db_url, schema):
    engine = create_engine(db_url)
    yield engine
    engine.dispose()
