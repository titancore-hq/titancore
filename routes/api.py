"""Declare the application's API routes.

The HTTP kernel discovers this file for each application instance.
"""

from app.http.controllers.welcome import WelcomeController
from app.http.middleware.request_id import RequestIdMiddleware
from titancore.routing import Router


def health() -> dict[str, str]:
    """Report HTTP readiness without contacting optional infrastructure.

    Returns:
        A small server readiness response.
    """
    return {"status": "ok"}


def register_routes(router: Router) -> None:
    """Register API routes and their shared middleware.

    Args:
        router: Application-owned route catalog.
    """

    def greetings() -> None:
        """Declare the versioned API routes.

        Controller construction uses the framework request scope.
        """
        router.get("/greetings/{name}", (WelcomeController, "greet")).name(
            "greetings.show"
        )

    def api() -> None:
        """Declare routes sharing diagnostic middleware.

        The catalog preserves nested group metadata.
        """
        router.get("/up", health).name("health")
        router.prefix("/api/v1").name("api.").group(greetings)

    router.middleware(RequestIdMiddleware()).group(api)


__all__ = ["register_routes"]
