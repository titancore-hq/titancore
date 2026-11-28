"""Compose the canonical Titanspan application for ASGI hosts.

Native framework providers are automatic. Trusted application providers are
discovered from this project's declared ``titanspan.providers`` entry points.
"""

from collections.abc import Mapping
from pathlib import Path
from typing import cast

from app.http.middleware.request_id import RequestIdMiddleware
from fastapi.staticfiles import StaticFiles
from titanspan.config import ConfigManager
from titanspan.contracts.foundation import ServiceProvider
from titanspan.foundation import Application, ApplicationBuilder
from titanspan.routing import Router

_APPLICATION_ROOT = Path(__file__).resolve().parents[1]
_PUBLIC_ASSETS = _APPLICATION_ROOT / "public" / "assets"


def create_application(
    *additional_providers: ServiceProvider,
) -> Application:
    """Build the application from its root and trusted provider inventory.

    Configuration is loaded by Titanspan from ``config/`` under the
    application root. Routes are discovered from ``routes/web.py`` and
    ``routes/api.py`` during startup. The canonical builder composition is
    completed by :func:`configure_application`.

    Args:
        *additional_providers: Host-specific providers, such as the native
            Console output binding, added to the same composition.

    Returns:
        One fully composed, not-yet-started Titanspan application.
    """
    builder = (
        Application.builder()
        .with_base_path(_APPLICATION_ROOT)
        .discover_providers()
    )
    for provider in additional_providers:
        builder.with_service_provider(provider)

    return configure_application(builder)


def configure_application(builder: ApplicationBuilder) -> Application:
    """Complete canonical app settings on a native application builder.

    This hook is shared by ASGI hosts, the native Console, and Titanspan's
    synchronous and asynchronous application test helpers.

    Args:
        builder: Framework builder with root, configuration, and providers
            already selected by the caller.

    Returns:
        One fully composed, not-yet-started Titanspan application.
    """
    application = (
        builder.with_logging(_logging_configuration())
        .with_route_middleware_alias("request-id", RequestIdMiddleware)
        .configure_route_middleware(_configure_route_middleware)
        .build()
    )
    application.asgi.mount(
        "/assets",
        StaticFiles(directory=_PUBLIC_ASSETS),
        name="public-assets",
    )
    return application


def _configure_route_middleware(router: Router) -> None:
    """Attach the request ID middleware to conventional route groups.

    Args:
        router: Application-owned Router configured before startup.
    """
    router.configure_middleware_group(
        "web",
        append=("request-id",),
    )
    router.configure_middleware_group(
        "api",
        append=("request-id",),
    )


def _logging_configuration() -> Mapping[str, object]:
    """Read the logging namespace through Titanspan's trusted loader.

    Returns:
        Native logging settings from ``config/logging.py``.

    Raises:
        TypeError: If the logging configuration is not a mapping.
    """
    configuration = ConfigManager(_APPLICATION_ROOT).load().get("logging")
    if not isinstance(configuration, Mapping):
        raise TypeError("The logging configuration must be a mapping.")
    return cast("Mapping[str, object]", configuration)
