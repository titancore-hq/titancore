"""Expose application-owned native models.

Models use Titanspan's SQLAlchemy-backed active record interface.
"""

from app.models.user import User

__all__ = ["User"]
