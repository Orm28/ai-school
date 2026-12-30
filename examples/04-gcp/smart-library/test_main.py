from fastapi.testclient import TestClient
from main import app
client = TestClient(app)

def test_ask():
    r = client.post("/ask", json={"question":"כמה ספרים אפשר לשאול?"})
    assert r.status_code == 200
    assert r.json()["sources"] == ["borrow"]

def test_unknown():
    assert client.post("/ask", json={"question":"גלידה"}).json()["sources"] == []
