"""Declare the skeleton's welcome and health endpoints with FastAPI.

Dishka injects application settings and the registered greeting service.
"""

from html import escape

from app.services.greeting import GreetingService
from config.settings import AppSettings
from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from titanspan.dependencies import FromDishka, inject

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
@inject
async def welcome(
    greeting: FromDishka[GreetingService],
) -> HTMLResponse:
    """Render the branded welcome page.

    Args:
        greeting: Application service resolved through Dishka.

    Returns:
        The HTML welcome page with a safely escaped message.
    """
    message = escape(greeting.welcome_message())
    content = (
        '<!doctype html><html lang="en"><head>'
        '<meta charset="utf-8"><meta name="viewport" '
        'content="width=device-width, initial-scale=1">'
        "<title>Titanspan</title>"
        '<link rel="stylesheet" href="/assets/app.css">'
        '</head><body><main class="welcome">'
        '<img class="mark" src="/assets/titanspan-mark.png" '
        'alt="Titanspan mark">'
        f'<p class="eyebrow">{message}</p>'
        "<h1>Engineer beyond limits.</h1>"
        '<p class="intro">Build your application on a small, '
        "dependency-first framework foundation.</p>"
        '<a href="/health">Check application health</a>'
        "</main></body></html>"
    )
    return HTMLResponse(content)


@router.get("/health")
@inject
async def health(
    settings: FromDishka[AppSettings],
) -> dict[str, str]:
    """Return configured application identity and health status.

    Args:
        settings: Application settings resolved through Dishka.

    Returns:
        A JSON-compatible readiness response.
    """
    return {"application": settings.app_name, "status": "ok"}
