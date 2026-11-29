"""Provide the application greeting used by its welcome endpoint.

This small service keeps displayed application identity out of route code.
"""


class GreetingService:
    """Create a greeting from the configured application name."""

    def __init__(self, application_name: str) -> None:
        """Store the application name for subsequent greeting calls.

        Args:
            application_name: Name selected by application settings.
        """
        self._application_name = application_name

    def welcome_message(self) -> str:
        """Return a welcome message for the current application.

        Returns:
            A short message containing the configured application name.
        """
        return f"Hello from {self._application_name}."
