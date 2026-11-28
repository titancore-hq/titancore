"""Verify the canonical hook preserves native application composition."""

from pathlib import Path

import pytest
from bootstrap.app import configure_application
from titanspan.testing import ApplicationTest


@pytest.mark.integration
def test_configure_application_preserves_test_root_and_overrides(
    tmp_path: Path,
) -> None:
    """Keep the root and logging overrides selected by native tests.

    Args:
        tmp_path: Isolated root used by Titanspan's native test helper.
    """
    config_directory = tmp_path / "config"
    config_directory.mkdir()
    app_configuration = config_directory / "app.py"
    app_configuration.write_text(
        'config = {"name": "Test root", "env": "test", "debug": False}\n',
        encoding="utf-8",
    )
    application_test = ApplicationTest(
        base_path=tmp_path,
        config={
            "logging": {
                "default": "test-console",
                "channels": {
                    "test-console": {
                        "driver": "console",
                        "level": "warning",
                    },
                },
            },
        },
        application_factory=configure_application,
    )

    with application_test:
        application = application_test.application
        assert application.base_path == tmp_path.resolve()
        assert application.config.get("app.name") == "Test root"
        assert application.logging.get_default_channel() == "test-console"
