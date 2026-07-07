"""Trivial domain logic demonstrating reuse of ``myproj.common``.

Replace this with real domain code when you copy the package.
"""

from __future__ import annotations

from dataclasses import dataclass

from myproj.common import get_logger

logger = get_logger(__name__)


@dataclass(frozen=True, slots=True)
class Greeting:
    """A greeting produced for a given recipient."""

    recipient: str
    message: str


def greet(name: str) -> Greeting:
    """Build a greeting for ``name``.

    Demonstrates importing a utility (``get_logger``) from ``myproj.common``.
    """
    cleaned = name.strip() or "world"
    greeting = Greeting(recipient=cleaned, message=f"Hello, {cleaned}!")
    logger.debug("Built greeting for %s", cleaned)
    return greeting
