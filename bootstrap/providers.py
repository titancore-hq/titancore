"""Declare explicit application and framework service providers.

Provider instances belong to one application lifecycle.
"""

from app.providers.app import AppServiceProvider
from titancore.container import Provider


PROVIDERS: list[type[Provider]] = [AppServiceProvider]

__all__ = ["PROVIDERS"]
