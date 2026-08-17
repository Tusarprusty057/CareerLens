from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_ok_status():
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == "CareerLens"
    assert body["database"] in ("connected", "disconnected")


def test_root_returns_welcome_message():
    response = client.get("/")
    assert response.status_code == 200
    assert "CareerLens" in response.json()["message"]
