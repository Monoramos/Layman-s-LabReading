from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_extract_txt():
    r = client.post("/extract", files={"file": ("lab.txt", b"Glucose 110 mg/dL", "text/plain")})
    assert r.status_code == 200
    assert "Glucose" in r.json()["text"]


def test_extract_rejects_other_types():
    r = client.post("/extract", files={"file": ("x.png", b"123", "image/png")})
    assert r.status_code == 415