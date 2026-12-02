"""List application providers shared by bootstrap and native test helpers.

The same provider classes are declared as ``titancore.providers`` entry
points so the framework's native CLI and workers discover the app services.
"""

from titancore.container import Provider
from app.providers.application import (
    AppServiceProvider,
)
from titancore.contracts.foundation import Provider

PROVIDER_TYPES: tuple[type[Provider], ...] = (
    AppServiceProvider
)


def application_providers() -> tuple[Provider, ...]:
    """Create fresh application providers for one Application instance.

    Returns:
        Provider instances in the declared application order.
    """
    return tuple(provider_type() for provider_type in PROVIDER_TYPES)
