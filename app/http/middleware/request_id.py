"""Add the native request identifier to every application response.

The middleware runs inside Titanspan's application and request contexts.
"""

from typing import cast

from starlette.responses import Response as StarletteResponse
from titanspan.contracts.http import (
    HttpRequest,
    HttpResponse,
    RequestHandler,
)


class RequestIdMiddleware:
    """Expose the native request identifier for support diagnostics.

    The header remains consistent across routes and short responses.
    """

    async def handle(
        self,
        request: HttpRequest,
        next_handler: RequestHandler,
    ) -> HttpResponse:
        """Continue the request and attach its identifier to the response.

        Args:
            request: Active Titanspan HTTP request.
            next_handler: Remaining middleware and endpoint handler.

        Returns:
            The downstream response with a request identifier header.
        """
        response = cast("object", await next_handler(request))
        if isinstance(response, HttpResponse):
            return response.with_header("X-Request-ID", request.request_id)

        if isinstance(response, StarletteResponse):
            # Route middleware receives raw Starlette responses until the
            # framework adapts them at the Router boundary.
            response.headers["X-Request-ID"] = request.request_id
            return cast("HttpResponse", response)

        message = "The route returned an unsupported HTTP response type."
        raise TypeError(message)
