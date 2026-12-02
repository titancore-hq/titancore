"""Define application commands for native Titancore Console discovery."""

from titancore.contracts import ConsoleOutput


def inspire(output: ConsoleOutput) -> None:
    """Display the Titancore application slogan.

    Args:
        output: Native terminal output resolved by the application Container.
    """
    output.write("Engineer beyond limits.")
