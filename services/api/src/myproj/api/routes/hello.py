"""Demo endpoint showing reuse of a domain package (``myproj.example``)."""

from __future__ import annotations

from fastapi import APIRouter

from myproj.example import greet

router = APIRouter(tags=["demo"])


@router.get("/hello/{name}")
async def hello(name: str) -> dict[str, str]:
    greeting = greet(name)
    return {"recipient": greeting.recipient, "message": greeting.message}
