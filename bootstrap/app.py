"""Compose the canonical Titancore application for ASGI hosts.

Native framework providers are automatic. Trusted application providers are
discovered from this project's declared ``titancore.providers`` entry points.
"""

from pathlib import Path

from app.http.middleware.request_id import RequestIdMiddleware

from titancore.foundation.application import Application

BASE_PATH = Path(__file__).resolve().parent.parent

app = (
    Application.configure(base_path=BASE_PATH)
    .with_routing(
        api=BASE_PATH / "routes" / "api.py",
        commands=BASE_PATH / "routes" / "console.py",
        health="/up",
    )
    .with_middleware(lambda middleware: None)
    .with_exceptions(
        lambda exceptions: exceptions.should_render_json_when(
            lambda request: (
                request.is_("api/*") or request.expects_json()
            ),
        ),
    )
    .create()
)

__all__ = ["app"]
