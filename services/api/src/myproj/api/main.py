"""Entrypoint for running the API with uvicorn."""

from __future__ import annotations

import uvicorn

from myproj.api.settings import ApiSettings


def main() -> None:
    settings = ApiSettings()
    uvicorn.run(
        "myproj.api.app:create_app",
        factory=True,
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level.lower(),
    )


if __name__ == "__main__":
    main()
