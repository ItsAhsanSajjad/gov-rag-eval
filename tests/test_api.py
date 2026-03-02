"""Tests for the FastAPI application."""
from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


def test_health() -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_evaluate_returns_answer() -> None:
    resp = client.post("/evaluate", json={
        "query": "budget allocation",
        "department_id": "DOF",
    })
    assert resp.status_code == 200
    body = resp.json()
    assert "answer" in body
    assert isinstance(body["sources"], list)


def test_evaluate_validates_input() -> None:
    resp = client.post("/evaluate", json={
        "query": "",
        "department_id": "DOF",
    })
    assert resp.status_code == 422
