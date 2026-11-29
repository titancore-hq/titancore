"""Expose the application to ASGI servers.

The bootstrap module creates and configures the canonical app instance.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from bootstrap.app import create_application

if TYPE_CHECKING:
    from fastapi import FastAPI

application = create_application()
app: FastAPI = application.asgi

__all__ = ["app", "application"]
