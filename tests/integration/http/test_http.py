"""Verify real route discovery, injection, and application shutdown.

The test suite uses the same composition root as Uvicorn.
"""

import pytest
from bootstrap.app import create_application
from fastapi.testclient import TestClient
from titancore import Application
from titancore.foundation.http import Kernel


@pytest.mark.integration
def test_api_routes(client: TestClient) -> None:
    """Serve readiness and injected controller responses.

    Args:
        client: Running canonical HTTP application.
    """
    health = client.get("/up")
    assert health.status_code == 200
    assert health.json() == {"status": "ok"}
    assert health.headers["x-request-id"]
    greeting = client.get("/api/v1/greetings/Ada")
    assert greeting.status_code == 200
    assert greeting.json() == {
        "application": "Titancore",
        "message": "Hello from Titancore, Ada!",
    }
    assert greeting.headers["x-request-id"] != health.headers["x-request-id"]
    assert client.get("/storage/app/private").status_code == 404
    assert client.get("/").status_code == 404


@pytest.mark.integration
def test_lifecycle_uses_canonical_composition() -> None:
    """Run lifecycle callbacks and stop the application after HTTP use.

    All hosts construct fresh application and provider instances.
    """
    application = create_application()
    events: list[str] = []
    application.booted(lambda _app: events.append("booted"))
    application.terminating(lambda _app: events.append("terminated"))
    with TestClient(Kernel(application).asgi) as client:
        assert application.is_booted()
        assert client.get("/up").status_code == 200
    assert not application.is_booted()
    assert events == ["booted", "terminated"]


@pytest.mark.integration
def test_environment_configures_application_name(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Use the application's loaded environment in provider configuration.

    Args:
        monkeypatch: Isolates the process configuration override.
    """
    monkeypatch.setenv("APP_NAME", "Example")
    application: Application = create_application()
    with TestClient(Kernel(application).asgi) as client:
        assert client.get("/api/v1/greetings/Ada").json() == {
            "application": "Example",
            "message": "Hello from Example, Ada!",
        }
