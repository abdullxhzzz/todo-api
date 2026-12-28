from fastapi.testclient import TestClient
from todo_api.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.json()["status"] == "ok"
    assert response.json()["version"]

def test_add_and_list_tasks():
    response = client.post("/tasks", json={"title": "learn CD"})
    assert response.status_code == 201
    assert {"title": "learn CD"} in client.get("/tasks").json()


