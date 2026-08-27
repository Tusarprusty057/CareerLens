"""
Phase 1 tests: prove the homepage renders and /health reports a real
(not faked) MongoDB status.

test_health_reports_ok_regardless_of_db intentionally does NOT assert
database == "connected", because these tests must pass whether or not
MongoDB is running yet. test_database_connection is the real
connectivity check — it skips (rather than fails) if MongoDB isn't up,
so Phase 1 setup can be verified incrementally: backend first,
database second.
"""
import pytest
from fastapi.testclient import TestClient

from app.database import database_is_reachable
from app.main import app

client = TestClient(app)


def test_homepage_renders_successfully():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "CareerLens" in response.text


def test_health_reports_ok_regardless_of_db():
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "CareerLens" in body["message"]
    assert body["database"] in ("connected", "disconnected")


def test_database_connection():
    """Real MongoDB connectivity check via the admin 'ping' command."""
    if not database_is_reachable():
        pytest.skip(
            "MongoDB not reachable — start MongoDB locally (see README), "
            "then re-run this test."
        )
    assert database_is_reachable() is True
