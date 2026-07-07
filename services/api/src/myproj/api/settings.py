"""Settings for the API service, extending the shared base."""

from __future__ import annotations

from myproj.common import BaseAppSettings


class ApiSettings(BaseAppSettings):
    service_name: str = "myproj-api"
    host: str = "0.0.0.0"
    port: int = 8000
