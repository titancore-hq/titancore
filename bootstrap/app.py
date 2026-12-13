from pathlib import Path

from titancore import Application

BASE_PATH = Path(__file__).resolve().parent.parent


def create_app() -> FastAPI:
    """Create the ASGI application served by uvicorn.

    Returns:
        The ASGI application served by uvicorn.
    """
    return (
        Application.configure(BASE_PATH)
        .with_routing(api=api_router(), health=("/health", "/up"))
        .with_middleware(*default_middleware())
        .with_exceptions(default_exception_handlers())
        .create()
    )


__all__ = ["BASE_PATH", "create_app"]
