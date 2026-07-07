"""Base application settings shared across services.

Each service subclasses :class:`BaseAppSettings` to add its own fields, e.g.::

    class ApiSettings(BaseAppSettings):
        host: str = "0.0.0.0"
        port: int = 8000

Values are read from environment variables and an optional ``.env`` file.
"""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseAppSettings(BaseSettings):
    """Common settings every service needs."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    env: str = "local"
    """Deployment environment: local / staging / production."""

    service_name: str = "myproj"
    """Human-readable service name, used in logs."""

    log_level: str = "INFO"
    """Root log level, e.g. DEBUG / INFO / WARNING."""
