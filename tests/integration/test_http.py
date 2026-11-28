"""Exercise native route discovery, dependency injection, and ASGI lifecycle."""

import pytest
from bootstrap.app import create_application
from fastapi.testclient import TestClient
from titanspan.testing import ApplicationTest, AsyncApplicationTest


@pytest.mark.integration
def test_http_routes_use_native_test_context(
    application_test: ApplicationTest,
) -> None:
    """Serve welcome, health, and API routes through native testing.

    The fixture closes the application after the in-process requests.
    """
    application = application_test.application
    client = application_test.client
    assert application.is_started

    welcome = client.get("/")
    assert welcome.status_code == 200
    assert welcome.headers["content-type"].startswith("text/html")
    assert welcome.headers["x-request-id"]
    assert "Engineer beyond limits." in welcome.text

    asset = client.get("/assets/titanspan-mark.png")
    assert asset.status_code == 200
    assert asset.headers["content-type"] == "image/png"

    health = client.get("/health")
    assert health.status_code == 200
    assert health.json() == {"status": "ok"}
    assert health.headers["x-request-id"]

    greeting = client.get("/api/v1/greetings/Ada")
    assert greeting.status_code == 200
    assert greeting.json() == {
        "application": "Titanspan",
        "message": "Hello from Titanspan, Ada!",
    }
    assert greeting.headers["x-request-id"]

    assert application.is_started


@pytest.mark.integration
@pytest.mark.anyio
async def test_async_test_helper_uses_canonical_application_factory(
    async_application_test: AsyncApplicationTest,
) -> None:
    """Serve the health route through canonical async test composition.

    Args:
        async_application_test: Native asynchronous app and ASGI client.
    """
    application = async_application_test.application
    async with async_application_test:
        response = await async_application_test.client.get("/health")
        asset = await async_application_test.client.get(
            "/assets/titanspan-mark.png",
        )

        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
        assert response.headers["x-request-id"]
        assert asset.status_code == 200
        assert asset.headers["content-type"] == "image/png"
        assert application.is_started

    assert not application.is_started


@pytest.mark.integration
def test_production_bootstrap_serves_only_public_assets() -> None:
    """Mount the tracked public assets and close the canonical application."""
    application = create_application()
    with TestClient(application.asgi) as client:
        health = client.get("/health")
        assert health.status_code == 200
        assert health.headers["x-request-id"]

        asset = client.get("/assets/titanspan-mark.png")
        assert asset.status_code == 200
        assert asset.headers["content-type"] == "image/png"
        assert b"<svg" not in asset.content
        private_path = client.get("/storage/app/private")
        assert private_path.status_code == 404

    assert not application.is_started
