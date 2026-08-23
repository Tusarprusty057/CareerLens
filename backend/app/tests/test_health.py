'''Tests for the Phase 1 landing page and health endpoint.'''
import pytest
from fastapi.testclient import TestClient

from app.database import database_is_reachable
from app.main import app

client = TestClient(app)


def test_root_renders_homepage():
    response = client.get('/')
    assert response.status_code == 200
    assert 'See your career.' in response.text


def test_health_reports_real_database_status():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'
    assert response.json()['message'] == 'CareerLens backend is running'
    assert response.json()['database'] in ('connected', 'disconnected')


def test_database_connection():
    '''MongoDB is optional in automated tests but is never faked.'''
    if not database_is_reachable():
        pytest.skip('MongoDB is not reachable; start it and rerun this test.')
    assert database_is_reachable() is True
