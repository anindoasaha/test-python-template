import asyncio

from myproj.worker import InMemoryConsumer, Message, Worker


async def test_worker_processes_all_messages() -> None:
    processed: list[str] = []

    async def handler(message: Message) -> None:
        processed.append(message.body.decode())

    consumer = InMemoryConsumer([Message(id="1", body=b"a"), Message(id="2", body=b"b")])
    worker = Worker(consumer, handler)

    async def stop_when_drained() -> None:
        await consumer.join()
        worker.request_stop()
        await consumer.publish(Message(id="_sentinel", body=b""))

    await asyncio.gather(worker.run(), stop_when_drained())

    assert processed == ["a", "b"]


async def test_worker_survives_handler_errors() -> None:
    seen: list[str] = []

    async def handler(message: Message) -> None:
        if message.id == "1":
            raise ValueError("boom")
        seen.append(message.id)

    consumer = InMemoryConsumer([Message(id="1", body=b""), Message(id="2", body=b"")])
    worker = Worker(consumer, handler)

    async def stop_when_drained() -> None:
        await consumer.join()
        worker.request_stop()
        await consumer.publish(Message(id="_sentinel", body=b""))

    await asyncio.gather(worker.run(), stop_when_drained())

    assert seen == ["2"]
