"""Expose the application through its separate HTTP kernel.

Uvicorn owns the server and invokes the kernel's ASGI lifespan.
"""

from bootstrap.app import create_application
from titancore.foundation.http import Kernel

application = create_application()
kernel = Kernel(application)
app = kernel.asgi

__all__ = ["app", "application", "kernel"]
