"""Declare application services through the framework's Dishka boundary.

Application-owned construction stays with the skeleton.
"""

from config.settings import AppSettings
from titanspan.dependencies import Provider, Scope, provide

from app.services.greeting import GreetingService


class ApplicationProvider(Provider):
    """Provide services scoped to the application lifetime."""

    @provide(scope=Scope.APP)
    def greeting_service(self, settings: AppSettings) -> GreetingService:
        """Build the greeting service from application settings.

        Args:
            settings: Validated settings registered during bootstrap.

        Returns:
            A service containing the configured application name.
        """
        return GreetingService(settings.app_name)
