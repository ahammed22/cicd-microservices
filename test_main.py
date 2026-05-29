from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_create_task():
    response = client.post("/tasks", json={
        "title": "Test Task",
        "description": "Test Description",
        "completed": False
    })
    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"


def test_get_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_delete_task():
    create = client.post("/tasks", json={
        "title": "To Delete",
        "description": "Will be deleted",
        "completed": False
    })
    task_id = create.json()["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
