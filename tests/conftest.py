"""Provide isolated settings and a real in-process application client.

The ASGI lifespan and Dishka provider integration run in each HTTP test.
"""

from collections.abc import Iterator

import pytest
from bootstrap.app import create_application
from config.settings import AppSettings
from fastapi.testclient import TestClient
from titanspan import Application


@pytest.fixture
def app_settings(monkeypatch: pytest.MonkeyPatch) -> AppSettings:
    """Supply deterministic environment values for an application test.

    Args:
        monkeypatch: Pytest environment patcher isolated to this test.

    Returns:
        Settings parsed through the real application settings model.
    """
    monkeypatch.setenv("APP_NAME", "Titanspan Test")
    monkeypatch.setenv("APP_ENV", "testing")
    monkeypatch.setenv("APP_DEBUG", "false")
    return AppSettings()


@pytest.fixture
def application(app_settings: AppSettings) -> Application:
    """Build one application with real providers and settings.

    Args:
        app_settings: Deterministic application configuration.

    Returns:
        A composed application whose ASGI lifespan is not yet started.
    """
    return create_application(app_settings)


@pytest.fixture
def http_client(application: Application) -> Iterator[TestClient]:
    """Start and close the real FastAPI application around each test.

    Args:
        application: Composed application with its registered providers.

    Yields:
        Starlette's in-process HTTP client.
    """
    with TestClient(application.asgi) as client:
        yield client
