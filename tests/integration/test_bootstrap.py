"""Verify canonical application construction and lifecycle boundaries.

These checks exercise the retained framework application directly.
"""

import pytest
from config.settings import APPLICATION_ROOT
from titanspan import Application, ApplicationLifecycleError


@pytest.mark.integration
def test_bootstrap_resolves_application_root(
    application: Application,
) -> None:
    """Use the skeleton root for application-relative resources.

    Args:
        application: Composed application supplied by the shared fixture.
    """
    assert application.base_path == APPLICATION_ROOT
    assert application.asgi.debug is False


@pytest.mark.integration
def test_services_require_the_application_lifespan(
    application: Application,
) -> None:
    """Reject container access before application startup.

    Args:
        application: Composed application supplied by the shared fixture.
    """
    with pytest.raises(ApplicationLifecycleError):
        _ = application.services
