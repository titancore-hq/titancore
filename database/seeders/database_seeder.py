"""Provide deterministic starter data for local application development.

The native Database Console resolves this seeder by its conventional name.
"""

from app.models.user import User
from titanspan.database import Seeder


class DatabaseSeeder(Seeder):
    """Provide deterministic starter data for local development.

    The sample record is selected by email so repeated runs remain safe.
    """

    def run(self) -> None:
        """Insert the deterministic factory user only when absent.

        The native Seeder transaction owns the write operation.
        """
        existing = User.query().where("email", "ada@example.test").first()
        if existing is None:
            User.factory().create()
