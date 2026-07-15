from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_chat():
    response = client.post("/api/chat", json={"message": "Explain the project", "style": "simple"})
    assert response.status_code == 200
    payload = response.json()
    assert "answer" in payload
    assert "sources" in payload
