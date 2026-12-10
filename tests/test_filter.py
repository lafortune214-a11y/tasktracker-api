"""Acceptance tests for story #2 - filter the list by status."""

import pytest

from app import create_app


@pytest.fixture
def client():
    return create_app({"TESTING": True}).test_client()


def test_filter_done_true_returns_only_done_tasks(client):
    done = client.post("/tasks", json={"title": "done"}).get_json()
    todo = client.post("/tasks", json={"title": "todo"}).get_json()
    client.patch(f"/tasks/{done['id']}/complete")
    data = client.get("/tasks?done=true").get_json()
    ids = [t["id"] for t in data]
    assert done["id"] in ids and todo["id"] not in ids
    assert all(t["done"] for t in data)
def test_filter_done_false_returns_only_incomplete_tasks(client):
    done = client.post("/tasks", json={"title": "Completed task"}).get_json()
    todo = client.post("/tasks", json={"title": "Incomplete task"}).get_json()

    client.patch(f"/tasks/{done['id']}/complete")

    response = client.get("/tasks?done=false")

    assert response.status_code == 200
    data = response.get_json()
    ids = [task["id"] for task in data]

    assert todo["id"] in ids
    assert done["id"] not in ids
    assert all(not task["done"] for task in data)

def test_filter_invalid_value_returns_400(client):
    assert client.get("/tasks?done=maybe").status_code == 400
