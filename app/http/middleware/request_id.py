"""Attach a server-generated identifier to API responses.

Incoming headers never select the identifier used for diagnostics.
"""

from uuid import uuid4

from starlette.middleware.base import RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response


class RequestIdMiddleware:
    """Add a diagnostic header around the route handler.

    Routing owns middleware order and request execution.
    """

    async def __call__(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        """Return the response with a fresh request identifier.

        Args:
            request: Active HTTP request.
            call_next: Remaining middleware and route handler.

        Returns:
            The downstream response with its diagnostic header.
        """
        response = await call_next(request)
        response.headers["X-Request-ID"] = uuid4().hex
        return response


__all__ = ["RequestIdMiddleware"]
