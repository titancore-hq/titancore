"""Exercise native framework commands and application command discovery."""

import pytest
from bootstrap.app import create_application
from titancore.console import Console
from titancore.console.cli import console as framework_console
from titancore.console.testing import ConsoleTester


@pytest.mark.integration
def test_native_catalog_discovers_application_inspire_command() -> None:
    """Keep application commands in the framework's native command catalog."""
    native_console = framework_console.discover_commands()
    result = ConsoleTester(native_console).invoke(["inspire"])

    assert result.exit_code == 0
    assert "Engineer beyond limits." in result.stdout


@pytest.mark.integration
def test_factory_console_preserves_native_and_application_commands() -> None:
    """Run native and app commands through canonical application composition."""
    native_console = framework_console.discover_commands()
    native_help = ConsoleTester(native_console).invoke(["--help"])
    application_console = Console(application_factory=create_application)
    application_help = ConsoleTester(application_console).invoke(["--help"])

    assert native_help.exit_code == 0
    assert "route:list" in native_help.stdout
    assert "inspire" in native_help.stdout
    assert application_help.exit_code == 0
    assert "route:list" in application_help.stdout
    assert "inspire" in application_help.stdout
    result = ConsoleTester(application_console).invoke(["inspire"])
    assert result.exit_code == 0
    assert "Engineer beyond limits." in result.stdout
