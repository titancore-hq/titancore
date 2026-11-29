"""Test the application greeting without framework infrastructure.

This unit test checks the service's concrete business behavior.
"""

import pytest
from app.services.greeting import GreetingService


@pytest.mark.unit
def test_welcome_message_uses_application_name() -> None:
    """Include the configured application name in the welcome message.

    The result reflects the value passed when the service is constructed.
    """
    greeting = GreetingService("Example App")

    assert greeting.welcome_message() == "Hello from Example App."
