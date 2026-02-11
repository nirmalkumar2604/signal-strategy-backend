# tests/test_api_integration.py

from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_run_strategy_api():
    payload = {
        "strategy_id": "st_api_1",
        "ce_price": 100,
        "pe_price": 80,
    }

    response = client.post(
        "/strategy/run/delta-neutral",
        json=payload,
    )

    assert response.status_code in (200, 201)


def test_status_api():
    response = client.get("/strategy/status")

    assert response.status_code == 200


def test_stop_strategy_api():
    response = client.post("/strategy/stop/st_api_1")

    # It may return 200 or 404 depending on state
    assert response.status_code in (200, 404)