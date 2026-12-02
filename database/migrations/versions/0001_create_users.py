"""Create the application users table through Alembic.

This revision targets PostgreSQL exclusively.
"""

import sqlalchemy as sa
from alembic import op

revision: str = "0001_create_users"
down_revision: str | None = None
branch_labels: str | None = None
depends_on: str | None = None


def upgrade() -> None:
    """Create the users table.

    Alembic owns the migration transaction.
    """
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("email", sa.String(), nullable=False, unique=True),
    )


def downgrade() -> None:
    """Remove the users table.

    This operation removes its stored application data.
    """
    op.drop_table("users")
