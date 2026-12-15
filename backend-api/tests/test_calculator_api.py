import pytest
from fastapi.testclient import TestClient

from app.api.calculator_api import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json() == {"status": "ok"}


@pytest.mark.parametrize(
    "path, a, b, expected",
    [("add", 2, 3, 5), ("subtract", 5, 3, 2), ("multiply", 4, 3, 12)],
)
def test_post_operations(path, a, b, expected):
    r = client.post(f"/{path}", json={"a": a, "b": b})
    assert r.status_code == 200
    assert r.json()["result"] == expected
    assert r.json()["operation"] == path


@pytest.mark.parametrize(
    "path, a, b, expected",
    [("add", 2, 3, 5), ("subtract", 5, 3, 2), ("multiply", 5, 3, 15)],
)
def test_get_operations(path, a, b, expected):
    r = client.get(f"/{path}", params={"a": a, "b": b})
    assert r.status_code == 200
    assert r.json()["result"] == expected


def test_calculate_ok():
    r = client.get("/calculate", params={"a": 6, "op": "*", "b": 7})
    assert r.status_code == 200
    assert r.json()["result"] == 42


def test_calculate_invalid_op():
    r = client.get("/calculate", params={"a": 1, "op": "/", "b": 2})
    assert r.status_code == 400


def test_invalid_body():
    r = client.post("/add", json={"a": "x", "b": 1})
    assert r.status_code == 422
