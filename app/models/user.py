"""Define an application-owned PostgreSQL user mapping.

SQLAlchemy owns model mapping; the framework supplies the declarative base.
"""

from sqlalchemy.orm import Mapped, mapped_column
from titancore.database import Model


class User(Model):
    """Represent an application user.

    Authentication policy and account retrieval remain application concerns.
    """

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(unique=True, nullable=False)


__all__ = ["User"]
