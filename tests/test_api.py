from fastapi.testclient import TestClient

from app.main import app


def test_orders_success():
    client = TestClient(app)
    r = client.get("/api/orders")
    assert r.status_code == 200
    data = r.json()
    assert data["count"] == 2
    assert len(data["orders"]) == 2


def test_orders_failure():
    client = TestClient(app)
    r = client.get("/api/orders", params={"fail": "true"})
    assert r.status_code == 500
    assert "error" in r.json()


def test_slow_endpoint():
    client = TestClient(app)
    r = client.get("/api/slow")
    assert r.status_code == 200
    assert "delay_seconds" in r.json()


def test_status_endpoint():
    client = TestClient(app)
    r = client.get("/api/status")
    assert r.status_code == 200
    data = r.json()
    assert data["health"] == "ok"
    assert "request_stats" in data


def test_root_endpoint():
    client = TestClient(app)
    r = client.get("/")
    assert r.status_code == 200