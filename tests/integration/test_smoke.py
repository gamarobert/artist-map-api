import pytest
import sqlalchemy


def test_engine(engine):
    with engine.begin() as connection:
        versions = connection.execute(
            sqlalchemy.text("SELECT PostGIS_Version()")
        ).fetchone()

        print(versions)
        assert versions is not None
