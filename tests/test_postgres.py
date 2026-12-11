"""Integration test against a real PostgreSQL (skipped without one).

Run it with a database:
    docker run -d --name pg-test -p 5432:5432
        -e POSTGRES_PASSWORD=test postgres:16-alpine
    export TEST_DATABASE_URL=postgresql://postgres:test@localhost:5432/postgres
    .venv/bin/python -m pytest -q tests/test_postgres.py
"""

import os

import pytest

from app import create_app

URL = os.environ.get("TEST_DATABASE_URL")
pytestmark = pytest.mark.skipif(not URL, reason="TEST_DATABASE_URL unset")


def _client():
    """A client on a brand-new application instance, same database."""
    return create_app({"TESTING": True, "DATABASE_URL": URL}).test_client()


def test_task_survives_a_new_app_instance():
    first = _client()
    created = first.post("/tasks", json={"title": "persist me"}).get_json()
    titles = [t["title"] for t in _client().get("/tasks").get_json()]
    assert created["title"] in titles


def test_complete_and_delete_reach_the_database():
    client = _client()
    task = client.post("/tasks", json={"title": "round trip"}).get_json()
    assert client.patch(f"/tasks/{task['id']}/complete").status_code == 200
    assert _client().get(f"/tasks/{task['id']}").get_json()["done"] is True
    assert client.delete(f"/tasks/{task['id']}").status_code == 204
    assert _client().get(f"/tasks/{task['id']}").status_code == 404


def test_titles_with_quotes_are_stored_as_text():
    client = _client()
    nasty = "x'); DROP TABLE tasks; --"
    created = client.post("/tasks", json={"title": nasty}).get_json()
    assert client.get(f"/tasks/{created['id']}").get_json()["title"] == nasty
    client.delete(f"/tasks/{created['id']}")
