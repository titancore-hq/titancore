"""Register application-owned services through the framework container.

The framework supplies service lifetimes and dependency resolution.
"""

from app.services.greeting import GreetingService
from titancore.config import Repository
from titancore.container import Provider, Scope, provide


class AppServiceProvider(Provider):
    """Provide application business services.

    Service construction uses the application's configuration repository.
    """

    @provide(scope=Scope.APP)
    def provide_greeting(self, configuration: Repository) -> GreetingService:
        """Build the application greeting service.

        Args:
            configuration: Bootstrapped application configuration.

        Returns:
            The application-scoped greeting service.
        """
        return GreetingService(configuration.string("app.name", "Titancore"))


__all__ = ["AppServiceProvider"]
