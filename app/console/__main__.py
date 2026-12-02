"""Start Titancore's command catalog with the canonical app factory.

The native Console retains framework commands and discovers app entry points.
"""

from bootstrap.app import create_application
from titancore.console import Console


def main() -> None:
    """Discover native commands and run them in the canonical composition.

    The framework owns command parsing, application context, and lifecycle.
    """
    console = Console(application_factory=create_application)
    console.discover_commands().run()


if __name__ == "__main__":
    main()
