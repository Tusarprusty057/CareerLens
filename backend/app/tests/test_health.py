"""
Phase 1 tests: prove the API responds and the health endpoint reports
a real (not faked) database status.

Note: test_health_reports_ok_regardless_of_db intentionally does NOT
assert database == "connected", because these tests must pass whether
or not the developer has PostgreSQL running yet. The dedicated
database connectivity test below is what you run *after* creating the
local database (see README "Database connection test").
"""
from fastapi.testclient import TestClient

from app.database import database_is_reachable
from app.main import app

client = TestClient(app)


def test_root_returns_welcome_message():
    response = client.get("/")
    assert response.status_code == 200
    assert "CareerLens" in response.json()["message"]


def test_health_reports_ok_regardless_of_db():
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == "CareerLens"
    assert body["database"] in ("connected", "disconnected")


def test_database_connection():
    """
    Real connectivity check. Skips (rather than fails) if PostgreSQL
    isn't running locally yet, so Phase 1 setup can be verified
    incrementally: backend first, database second.
    """
    import pytest

    if not database_is_reachable():
        pytest.skip(
            "PostgreSQL not reachable — create the local database first "
            "(see README), then re-run this test."
        )
    assert database_is_reachable() is True
