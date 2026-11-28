"""Define the small application User model used by the Database example.

Titanspan owns the model API and SQLAlchemy owns declarative mapping.
"""

from collections.abc import Mapping
from typing import ClassVar

from sqlalchemy.orm import Mapped, mapped_column
from titanspan.database import Model


class User(Model):
    """Represent one application user with a name and unique email address.

    The factory defaults are deterministic and safe for local development.
    """

    table: ClassVar[str | None] = "users"
    fillable: ClassVar[tuple[str, ...]] = ("name", "email")
    factory_attributes: ClassVar[Mapping[str, object]] = {
        "name": "Ada Lovelace",
        "email": "ada@example.test",
    }

    name: Mapped[str] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(unique=True, nullable=False)
