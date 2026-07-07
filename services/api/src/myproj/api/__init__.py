"""FastAPI HTTP service."""

from myproj.api.app import create_app
from myproj.api.settings import ApiSettings

__all__ = ["ApiSettings", "create_app"]
