"""Create the initial application users table.

The Alembic revision metadata is consumed by Titancore's MigrationManager.
"""

from collections.abc import Sequence

from titancore.database import Migration, Schema, run_migration

revision: str = "0001_create_users"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


class CreateUsersTableMigration(Migration):
    """Create or remove the application users table.

    The migration keeps the User mapping and SQLite schema aligned.
    """

    def up(self) -> None:
        """Create the users table and its unique email constraint."""
        with Schema.create("users") as table:
            table.id()
            table.string("name")
            table.string("email")
            table.unique("email")
            table.timestamps()

    def down(self) -> None:
        """Remove the users table introduced by this revision."""
        with Schema.drop_if_exists("users"):
            pass


def upgrade() -> None:
    """Apply this revision through Alembic.

    The framework calls this entry point for forward migration.
    """
    run_migration(CreateUsersTableMigration(), "up")


def downgrade() -> None:
    """Reverse this revision through Alembic.

    The framework calls this entry point during rollback.
    """
    run_migration(CreateUsersTableMigration(), "down")
