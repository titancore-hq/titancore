"""Run the application migration against real PostgreSQL.

Each test owns a unique schema and removes it after verification.
"""

import importlib
import os
from uuid import uuid4

import psycopg
import pytest
from alembic.migration import MigrationContext
from alembic.operations import Operations
from app.models.user import User
from sqlalchemy import create_engine, insert, inspect, select, text


def database_url() -> str:
    """Find the local test database or use the explicit CI connection.

    Returns:
        A Psycopg SQLAlchemy PostgreSQL URL.

    Raises:
        RuntimeError: If no configured or local test database is available.
    """
    configured = os.environ.get("TITANCORE_TEST_DATABASE_URL")
    if configured:
        return configured
    for host in ("/tmp", "/var/run/postgresql", "localhost"):
        try:
            with psycopg.connect(
                dbname="titancore_test", host=host, connect_timeout=2
            ):
                return "postgresql+psycopg:///titancore_test?host=" + host
        except psycopg.OperationalError:
            continue
    raise RuntimeError("Create the local titancore_test PostgreSQL database.")


@pytest.mark.integration
def test_postgres_migration_and_model() -> None:
    """Apply and reverse the real migration with mapped model data.

    The schema is isolated from application and other test data.
    """
    revision = importlib.import_module(
        "database.migrations.versions.0001_create_users"
    )
    schema = "test_" + uuid4().hex
    engine = create_engine(database_url())
    try:
        with engine.begin() as connection:
            connection.execute(text(f'CREATE SCHEMA "{schema}"'))
            connection.execute(text(f'SET LOCAL search_path TO "{schema}"'))
            context = MigrationContext.configure(connection)
            with Operations.context(context):
                revision.upgrade()
                connection.execute(
                    insert(User).values(name="Ada", email="ada@example.test")
                )
                assert connection.execute(select(User.name)).scalar_one() == (
                    "Ada"
                )
                revision.downgrade()
            assert "users" not in inspect(connection).get_table_names(
                schema=schema
            )
            connection.execute(text(f'DROP SCHEMA "{schema}"'))
    finally:
        engine.dispose()
