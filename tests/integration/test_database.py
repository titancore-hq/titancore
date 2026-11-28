"""Exercise the native SQLite migration, model, factory, and seeder APIs."""

from pathlib import Path
from shutil import copy2

import pytest
from app.models.user import User
from bootstrap.app import configure_application, create_application
from titanspan.console import Console
from titanspan.console.testing import ConsoleTester
from titanspan.database import (
    MigrationManager,
    assert_database_count,
    assert_database_empty,
    assert_database_has,
    database_test_transaction,
)
from titanspan.testing import ApplicationTest

_APPLICATION_ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.integration
def test_sqlite_migration_factory_and_seeder_use_native_apis(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Run the application Database example against isolated SQLite.

    Args:
        tmp_path: Pytest-owned directory for the disposable SQLite file.
        monkeypatch: Isolates the database path for Console command runs.
    """
    database_file = tmp_path / "application.sqlite"
    migration_source = (
        _APPLICATION_ROOT
        / "database"
        / "migrations"
        / "versions"
        / "0001_create_users.py"
    )
    migration_directory = tmp_path / "database" / "migrations" / "versions"
    migration_directory.mkdir(parents=True)
    copy2(migration_source, migration_directory / migration_source.name)
    route_directory = tmp_path / "routes"
    route_directory.mkdir()
    for route_name in ("web.py", "api.py"):
        copy2(
            _APPLICATION_ROOT / "routes" / route_name,
            route_directory / route_name,
        )
    test_application = ApplicationTest(
        base_path=tmp_path,
        application_factory=configure_application,
        config={
            "database": {
                "default": "sqlite",
                "connections": {
                    "sqlite": {
                        "driver": "sqlite",
                        "database": str(database_file),
                    },
                },
            },
        },
    )

    with test_application:
        application = test_application.application
        with application.context():
            migration_manager = application.container.make(MigrationManager)
            migration_manager.upgrade()

            with database_test_transaction():
                created = User.factory().create(
                    {"name": "Grace Hopper", "email": "grace@example.test"},
                )
                assert created.name == "Grace Hopper"
                assert created.email == "grace@example.test"
                assert User.find(created.id) is not None

                assert_database_count("users", 1)

            assert_database_empty("users")

    assert not test_application.application.is_started
    assert database_file.is_file()

    monkeypatch.setenv("DB_CONNECTION", "sqlite")
    monkeypatch.setenv("DB_DATABASE", str(database_file))
    console = Console(application_factory=create_application)
    first_seed = ConsoleTester(console).invoke(["db:seed", "--force"])
    second_seed = ConsoleTester(console).invoke(["db:seed", "--force"])

    assert first_seed.exit_code == 0
    assert "Database seeding completed." in first_seed.stdout
    assert second_seed.exit_code == 0

    verification = ApplicationTest(
        base_path=tmp_path,
        application_factory=configure_application,
        config={
            "database": {
                "default": "sqlite",
                "connections": {
                    "sqlite": {
                        "driver": "sqlite",
                        "database": str(database_file),
                    },
                },
            },
        },
    )
    with verification, verification.application.context():
        assert_database_count("users", 1)
        assert_database_has(
            "users",
            {"email": "ada@example.test"},
        )
