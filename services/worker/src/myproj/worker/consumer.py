"""Queue abstraction.

``MessageConsumer`` is the seam between the worker and any message broker. The
template ships only :class:`InMemoryConsumer` (no external dependency); to use a
real broker, implement this protocol for it (Redis Streams, RabbitMQ/aio-pika,
Kafka/aiokafka, SQS, ...) and pass your implementation to :class:`~myproj.worker.runner.Worker`.
"""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator
from dataclasses import dataclass, field
from typing import Protocol, runtime_checkable


@dataclass(frozen=True, slots=True)
class Message:
    """A single message pulled from a queue."""

    id: str
    body: bytes
    attributes: dict[str, str] = field(default_factory=dict)


@runtime_checkable
class MessageConsumer(Protocol):
    """A source of messages.

    Implementations connect to a broker and yield messages until cancelled.
    ``ack`` marks a message as successfully processed.
    """

    def consume(self) -> AsyncIterator[Message]:
        """Yield messages as they arrive (an async iterator)."""
        ...

    async def ack(self, message: Message) -> None:
        """Acknowledge successful processing of ``message``."""
        ...


class InMemoryConsumer:
    """In-memory stub consumer, useful for local runs and tests.

    Seed it with messages; ``consume`` drains the internal queue and then waits
    for more (until cancelled). ``ack`` is a no-op.
    """

    def __init__(self, messages: list[Message] | None = None) -> None:
        self._queue: asyncio.Queue[Message] = asyncio.Queue()
        for message in messages or []:
            self._queue.put_nowait(message)

    async def publish(self, message: Message) -> None:
        """Push a message onto the in-memory queue."""
        await self._queue.put(message)

    async def join(self) -> None:
        """Block until every published message has been processed (acked via task_done)."""
        await self._queue.join()

    async def consume(self) -> AsyncIterator[Message]:
        while True:
            message = await self._queue.get()
            try:
                yield message
            finally:
                self._queue.task_done()

    async def ack(self, message: Message) -> None:  # noqa: ARG002 - stub
        return None
