"""Worker entrypoint.

Wires an :class:`InMemoryConsumer` (seeded with demo messages) to a handler that
reuses the ``myproj.example`` domain package, then runs the worker.

To use a real broker, replace ``InMemoryConsumer`` with your own
:class:`~myproj.worker.consumer.MessageConsumer` implementation and add the broker
client to this service's ``pyproject.toml``.
"""

from __future__ import annotations

import asyncio

from myproj.common import configure_logging, get_logger
from myproj.example import greet
from myproj.worker.consumer import InMemoryConsumer, Message
from myproj.worker.runner import Worker
from myproj.worker.settings import WorkerSettings

logger = get_logger(__name__)


async def handle(message: Message) -> None:
    """Example handler: decode the body and run domain logic."""
    name = message.body.decode("utf-8")
    greeting = greet(name)
    logger.info("Processed message %s -> %s", message.id, greeting.message)


def _demo_messages() -> list[Message]:
    return [
        Message(id="1", body=b"Ada"),
        Message(id="2", body=b"Linus"),
        Message(id="3", body=b"Grace"),
    ]


async def run() -> None:
    settings = WorkerSettings()
    configure_logging(settings.log_level)
    logger.info("Starting %s (env=%s)", settings.service_name, settings.env)

    consumer = InMemoryConsumer(_demo_messages())
    worker = Worker(consumer, handle)
    worker.install_signal_handlers()

    # The in-memory demo has a finite set of messages; stop once they're drained
    # so `make run-worker` exits cleanly. A real broker would run indefinitely.
    async def stop_when_drained() -> None:
        await consumer.join()
        worker.request_stop()
        await consumer.publish(Message(id="_sentinel", body=b""))

    await asyncio.gather(worker.run(), stop_when_drained())


def main() -> None:
    asyncio.run(run())


if __name__ == "__main__":
    main()
