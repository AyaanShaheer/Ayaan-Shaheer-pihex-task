import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_schema_compliance():
    payload = {"question": "What happens on 401?"}
    r = client.post("/ask", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "answer" in data
    assert 0 <= data["confidence"] <= 1
    assert data["category"] in {"api", "security", "pricing", "support", "other"}
    assert isinstance(data["sources"], list)

def test_unknown_question():
    r = client.post("/ask", json={"question": "blabla"})
    assert r.status_code == 200
    assert r.json()["category"] == "other"