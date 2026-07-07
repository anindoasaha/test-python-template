"""FastAPI application factory."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from myproj.api.routes import health, hello
from myproj.api.settings import ApiSettings
from myproj.common import configure_logging, get_logger

logger = get_logger(__name__)


def create_app(settings: ApiSettings | None = None) -> FastAPI:
    """Build and configure the FastAPI app.

    Passed to uvicorn with ``factory=True`` so each worker builds its own app.
    """
    settings = settings or ApiSettings()
    configure_logging(settings.log_level)

    @asynccontextmanager
    async def lifespan(_: FastAPI) -> AsyncIterator[None]:
        logger.info("Starting %s (env=%s)", settings.service_name, settings.env)
        yield
        logger.info("Stopping %s", settings.service_name)

    app = FastAPI(title=settings.service_name, lifespan=lifespan)
    app.state.settings = settings

    app.include_router(health.router)
    app.include_router(hello.router)
    return app
