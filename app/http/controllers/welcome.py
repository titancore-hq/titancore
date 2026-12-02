"""Return the application API greeting response."""

from app.services.greeting import GreetingService


class WelcomeController:
    """Serve configured API greetings.

    The action delegates message creation to the application service.
    """

    def __init__(self, greeting: GreetingService) -> None:
        """Retain the service resolved by the Titancore container.

        Args:
            greeting: Application-owned greeting service.
        """
        self._greeting = greeting

    def greet(self, name: str) -> dict[str, str]:
        """Return a JSON greeting for one path parameter.

        Args:
            name: Recipient supplied in the route path.

        Returns:
            The configured application name and greeting.
        """
        return {
            "application": self._greeting.application_name,
            "message": self._greeting.greet(name),
        }
