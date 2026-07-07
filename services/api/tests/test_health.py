from fastapi.testclient import TestClient

from myproj.api import create_app


def test_health() -> None:
    with TestClient(create_app()) as client:
        resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_hello_uses_domain_package() -> None:
    with TestClient(create_app()) as client:
        resp = client.get("/hello/Ada")
    assert resp.status_code == 200
    assert resp.json() == {"recipient": "Ada", "message": "Hello, Ada!"}
