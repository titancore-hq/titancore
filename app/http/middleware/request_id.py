"""Add the native request identifier to every application response.

The middleware runs inside Titanspan's application and request contexts.
"""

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
        response = await next_handler(request)
        return response.with_header("X-Request-ID", request.request_id)
