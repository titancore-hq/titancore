"""Define environment-backed settings owned by the application.

Pydantic Settings performs parsing and validation through the framework base.
"""

from pathlib import Path

from pydantic import Field
from pydantic_settings import SettingsConfigDict
from titanspan import Settings

APPLICATION_ROOT = Path(__file__).resolve().parents[1]


class AppSettings(Settings):
    """Hold identity and environment options for this application."""

    model_config = SettingsConfigDict(
        env_file=APPLICATION_ROOT / ".env",
        extra="ignore",
    )

    app_name: str = Field(default="Titanspan", validation_alias="APP_NAME")
    environment: str = Field(default="local", validation_alias="APP_ENV")
    debug: bool = Field(default=False, validation_alias="APP_DEBUG")


__all__ = ["APPLICATION_ROOT", "AppSettings"]
