"""Exercise FastAPI routes and the real Dishka integration.

Requests run through Starlette's test client and the app lifespan.
"""

import pytest
from fastapi.testclient import TestClient
from titanspan import Application, ApplicationLifecycleError


@pytest.mark.integration
def test_welcome_page_uses_the_injected_greeting(
    http_client: TestClient,
) -> None:
    """Render a welcome page from the application-scoped service.

    Args:
        http_client: In-process client with the app lifespan running.
    """
    response = http_client.get("/")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert "Hello from Titanspan Test." in response.text
    assert "Engineer beyond limits." in response.text


@pytest.mark.integration
def test_health_endpoint_uses_registered_settings(
    http_client: TestClient,
) -> None:
    """Return application identity from the Dishka settings binding.

    Args:
        http_client: In-process client with the app lifespan running.
    """
    response = http_client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "application": "Titanspan Test",
        "status": "ok",
    }


@pytest.mark.integration
def test_public_logo_is_served_from_the_assets_directory(
    http_client: TestClient,
) -> None:
    """Serve the tracked branding through Starlette static files.

    Args:
        http_client: In-process client with the app lifespan running.
    """
    response = http_client.get("/assets/titanspan-mark.png")

    assert response.status_code == 200
    assert response.headers["content-type"] == "image/png"
    assert response.content


@pytest.mark.integration
def test_asgi_lifespan_closes_the_dishka_container(
    application: Application,
) -> None:
    """Close application services after Starlette exits its lifespan.

    Args:
        application: Composed application with registered settings.
    """
    with TestClient(application.asgi) as client:
        assert client.get("/health").status_code == 200
        assert application.services is not None

    with pytest.raises(ApplicationLifecycleError):
        _ = application.services
