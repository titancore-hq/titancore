"""Declare explicit application and framework service providers.

Provider instances belong to one application lifecycle.
"""

from pathlib import Path

from app.providers.service_provider import AppServiceProvider
from titancore.container import Provider
from titancore.database import DatabaseServiceProvider
from titancore.filesystem import FilesystemServiceProvider
from titancore.hashing import HashingServiceProvider
from titancore.validation import ValidationServiceProvider


def application_providers(base_path: Path) -> tuple[Provider, ...]:
    """Create providers with application-owned configuration.

    Args:
        base_path: Root for local filesystem disks.

    Returns:
        Fresh providers for the new application.
    """
    return (
        AppServiceProvider(),
        DatabaseServiceProvider(),
        FilesystemServiceProvider(base_path),
        HashingServiceProvider(),
        ValidationServiceProvider(),
    )


__all__ = ["application_providers"]
