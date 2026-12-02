"""Share real Titancore application test contexts across the suite."""

from collections.abc import Iterator
from pathlib import Path

import pytest
from bootstrap.app import configure_application
from titancore.testing import ApplicationTest, AsyncApplicationTest

_APPLICATION_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def application_test() -> Iterator[ApplicationTest]:
    """Start one synchronous native test application for a test.

    Yields:
        The real Application and in-process ASGI client.
    """
    test_application = ApplicationTest(
        base_path=_APPLICATION_ROOT,
        application_factory=configure_application,
    )
    with test_application:
        yield test_application


@pytest.fixture
def async_application_test() -> AsyncApplicationTest:
    """Create one asynchronous native test application for a test.

    Returns:
        The real Application and asynchronous in-process ASGI client context.
    """
    return AsyncApplicationTest(
        base_path=_APPLICATION_ROOT,
        application_factory=configure_application,
    )
