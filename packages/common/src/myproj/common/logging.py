"""Consistent logging setup shared by every service in the workspace."""

from __future__ import annotations

import logging

_LOG_FORMAT = "%(asctime)s %(levelname)-8s %(name)s: %(message)s"

_configured = False


def configure_logging(level: str | int = "INFO") -> None:
    """Configure root logging once, idempotently.

    Call this at service startup. Repeated calls only update the level so that
    importing libraries cannot accidentally reset handlers.
    """
    global _configured

    if isinstance(level, str):
        level = logging.getLevelNamesMapping().get(level.upper(), logging.INFO)

    if not _configured:
        logging.basicConfig(level=level, format=_LOG_FORMAT)
        _configured = True
    else:
        logging.getLogger().setLevel(level)


def get_logger(name: str) -> logging.Logger:
    """Return a named logger. Use ``get_logger(__name__)`` in modules."""
    return logging.getLogger(name)
