"""Worker run loop: pull messages from a consumer and dispatch to a handler."""

from __future__ import annotations

import asyncio
import signal
from collections.abc import Awaitable, Callable

from myproj.common import get_logger
from myproj.worker.consumer import Message, MessageConsumer

logger = get_logger(__name__)

Handler = Callable[[Message], Awaitable[None]]
"""An async callable that processes a single message."""


class Worker:
    """Drives a :class:`MessageConsumer`, dispatching each message to a handler."""

    def __init__(self, consumer: MessageConsumer, handler: Handler) -> None:
        self._consumer = consumer
        self._handler = handler
        self._stop = asyncio.Event()

    def request_stop(self) -> None:
        """Ask the run loop to finish after the current message."""
        self._stop.set()

    def install_signal_handlers(self) -> None:
        """Stop gracefully on SIGINT/SIGTERM (call from the running loop)."""
        loop = asyncio.get_running_loop()
        for sig in (signal.SIGINT, signal.SIGTERM):
            loop.add_signal_handler(sig, self.request_stop)

    async def run(self) -> None:
        """Consume and process messages until stopped."""
        logger.info("Worker started")
        async for message in self._consumer.consume():
            if self._stop.is_set():
                break
            try:
                await self._handler(message)
                await self._consumer.ack(message)
            except Exception:  # noqa: BLE001 - keep the loop alive on failures
                logger.exception("Failed to process message %s", message.id)
            if self._stop.is_set():
                break
        logger.info("Worker stopped")
