"""Compose application-owned providers and settings.

The separate HTTP kernel owns routing and ASGI lifecycle integration.
"""

from pathlib import Path
from typing import cast

from titancore import Application
from titancore.config import Repository
from titancore.foundation.bootstrap import default_bootstrappers
from titancore.support import Env

from bootstrap.providers import application_providers

BASE_PATH = Path(__file__).resolve().parent.parent


def create_application(base_path: Path = BASE_PATH) -> Application:
    """Create a fresh application using the framework's public API.

    Args:
        base_path: Trusted application root for configuration and storage.

    Returns:
        The composed application, ready for a host to start.
    """
    application = Application(base_path)
    application.bootstrap_with(default_bootstrappers())
    environment = cast("Env", application.make(Env))
    configuration = cast("Repository", application.make(Repository))
    configuration.set("app.name", environment.get("APP_NAME", "Titancore"))
    configuration.set(
        "database.url",
        environment.get(
            "DATABASE_URL",
            "postgresql+psycopg://localhost/titancore",
        ),
    )
    for provider in application_providers(base_path):
        application.register(provider)
    return application


__all__ = ["BASE_PATH", "create_application"]
