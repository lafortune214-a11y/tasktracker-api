import pytest

INVALID_PAYLOADS = [{}, {"title": ""}, {"title": "   "}, {"title": 7}]


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_create_task_returns_created_task(client):
    response = client.post("/tasks", json={"title": "Buy milk"})
    assert response.status_code == 201
    assert response.get_json() == {
        "id": 1,
        "title": "Buy milk",
        "done": False,
    }


@pytest.mark.parametrize("payload", INVALID_PAYLOADS)
def test_create_task_rejects_invalid_payloads(client, payload):
    response = client.post("/tasks", json=payload)
    assert response.status_code == 400


def test_list_tasks_returns_creation_order(client):
    client.post("/tasks", json={"title": "First"})
    client.post("/tasks", json={"title": "Second"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert [task["title"] for task in response.get_json()] == ["First", "Second"]


def test_complete_task(client):
    created = client.post("/tasks", json={"title": "First"}).get_json()
    response = client.patch(f"/tasks/{created['id']}/complete")
    assert response.status_code == 200
    assert response.get_json()["done"] is True


def test_complete_unknown_task_returns_404(client):
    response = client.patch("/tasks/999/complete")
    assert response.status_code == 404


def test_get_task_by_id(client):
    created = client.post("/tasks", json={"title": "First"}).get_json()
    response = client.get(f"/tasks/{created['id']}")
    assert response.status_code == 200
    assert response.get_json() == created


def test_get_unknown_task_returns_404(client):
    response = client.get("/tasks/999")
    assert response.status_code == 404
