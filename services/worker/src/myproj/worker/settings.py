"""Settings for the worker service, extending the shared base."""

from __future__ import annotations

from myproj.common import BaseAppSettings


class WorkerSettings(BaseAppSettings):
    service_name: str = "myproj-worker"
