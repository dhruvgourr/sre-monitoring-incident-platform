from fastapi.testclient import TestClient

from app.main import app


def test_healthz_returns_200():
    client = TestClient(app)
    r = client.get("/healthz")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "ok"


def test_readyz_returns_200():
    client = TestClient(app)
    r = client.get("/readyz")
    assert r.status_code == 200
    data = r.json()
    assert data["ready"] is True


def test_metrics_endpoint():
    client = TestClient(app)
    r = client.get("/metrics")
    assert r.status_code == 200
    assert "http_requests_total" in r.text
    assert "application_health_status" in r.text