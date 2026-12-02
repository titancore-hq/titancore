"""Share canonical application composition with integration tests.

Tests start the real HTTP kernel and its managed application lifecycle.
"""

from collections.abc import Iterator

import pytest
from bootstrap.app import create_application
from fastapi.testclient import TestClient
from titancore import Application
from titancore.foundation.http import Kernel


@pytest.fixture
def application(monkeypatch: pytest.MonkeyPatch) -> Application:
    """Create an independent application for each test.

    Args:
        monkeypatch: Isolates the example from developer identity settings.

    Returns:
        The canonical composition before startup.
    """
    monkeypatch.setenv("APP_NAME", "Titancore")
    return create_application()


@pytest.fixture
def client(application: Application) -> Iterator[TestClient]:
    """Start and stop the real ASGI host.

    Args:
        application: Application whose lifecycle the kernel owns.

    Yields:
        An in-process HTTP client.
    """
    with TestClient(Kernel(application).asgi) as connection:
        yield connection
