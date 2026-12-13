"""Declare the application's API routes.

The HTTP kernel discovers this file for each application instance.
"""

from app.http.controllers.welcome import WelcomeController
from app.http.middleware.request_id import RequestIdMiddleware
from titancore.facades import Route


def health():
    return {"status": "Ok"}


def api():
    def greetings():
        Route.get("/greetings/{name}", (WelcomeController, "greet")).name(
            "greetings.show"
        )

    Route.prefix("/api/v1").name("api.").group(greetings)


Route.get("/up", health).name("health")
Route.middleware(RequestIdMiddleware()).group(api)
