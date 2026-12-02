"""Declare application-specific service and Queue provider behavior.

Foundation continues to register all other native framework providers.
"""

from app.services.greeting import GreetingService
from titanspan.container import Provider


class AppServiceProvider(Provider):
    """Bind services owned by the application to Titanspan's Container."""

    def register(self) -> None:
        """Register the greeting service used by the API example.

        Args:
            container: Canonical application service registry.
        """
        self.alias_service(GreetingService, GreetingService)
