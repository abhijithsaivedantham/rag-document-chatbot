from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_ask_valid():
    r = client.post("/ask", json={"question": "What is RAG?"})
    assert r.status_code == 200
    assert "answer" in r.json()


def test_ask_empty_question_is_400():
    r = client.post("/ask", json={"question": ""})
    assert r.status_code == 400


def test_ask_missing_field_is_422():
    r = client.post("/ask", json={})
    assert r.status_code == 422


def test_ask_wrong_type_is_422():
    r = client.post("/ask", json={"question": "hi", "k": "many"})
    assert r.status_code == 422