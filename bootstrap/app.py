"""Compose framework services and FastAPI endpoints for the application.

Titanspan owns the application lifecycle and Dishka container integration.
FastAPI and Starlette own HTTP routing and static-file serving.
"""

from app.providers.application import ApplicationProvider
from config.settings import APPLICATION_ROOT, AppSettings
from fastapi.staticfiles import StaticFiles
from routes.web import router
from titanspan import Application

PUBLIC_ASSETS = APPLICATION_ROOT / "public" / "assets"


def create_application(
    settings: AppSettings | None = None,
) -> Application:
    """Build the canonical application with its settings and provider.

    Args:
        settings: Optional validated settings, useful for isolated hosts.

    Returns:
        The composed application before its ASGI lifespan starts.
    """
    selected_settings = settings if settings is not None else AppSettings()
    application = Application(
        base_path=APPLICATION_ROOT,
        providers=(ApplicationProvider(),),
        settings=selected_settings,
    )
    application.asgi.debug = selected_settings.debug
    application.asgi.include_router(router)
    application.asgi.mount(
        "/assets",
        StaticFiles(directory=PUBLIC_ASSETS),
        name="public-assets",
    )
    return application
