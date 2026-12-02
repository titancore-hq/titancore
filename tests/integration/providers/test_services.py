"""Exercise the application's real library service bindings.

Local filesystem and hashing operations need no external services.
"""

import asyncio

import pytest
from titancore import Application
from titancore.filesystem import FilesystemManager
from titancore.hashing import HashManager


@pytest.mark.integration
def test_registered_services(application: Application) -> None:
    """Resolve and use providers inside the application lifecycle.

    Args:
        application: Canonical application before startup.
    """

    async def exercise() -> None:
        """Use real hashing and close provider-owned resources.

        The lifecycle closes even if an assertion fails.
        """
        async with application:
            hashing = await application.get(HashManager)
            hashed = await hashing.make("test-password")
            assert await hashing.check("test-password", hashed)
            assert not await hashing.check("incorrect", hashed)
            filesystem = await application.get(FilesystemManager)
            disk = filesystem.disk()
            await disk.put("testing/welcome.txt", "ready")
            try:
                assert await disk.get("testing/welcome.txt") == b"ready"
            finally:
                await disk.delete("testing/welcome.txt")

    asyncio.run(exercise())
