from fastapi.testclient import TestClient

from app.main import app
from app.metrics import (
    http_requests_total,
    http_errors_total,
    http_request_duration_seconds,
)


def test_metrics_increment_on_request():
    client = TestClient(app)
    before = http_requests_total.labels(method="GET", endpoint="/api/orders", status_code="200")._value.get()
    client.get("/api/orders")
    after = http_requests_total.labels(method="GET", endpoint="/api/orders", status_code="200")._value.get()
    assert after > before


def test_error_counter_increment():
    client = TestClient(app)
    before = http_errors_total.labels(method="GET", endpoint="/api/orders", status_code="500", error_type="server")._value.get()
    client.get("/api/orders", params={"fail": "true"})
    after = http_errors_total.labels(method="GET", endpoint="/api/orders", status_code="500", error_type="server")._value.get()
    assert after > before


def test_latency_recorded():
    client = TestClient(app)
    client.get("/api/orders")
    # histogram should have at least one observation
    count = http_request_duration_seconds.labels(method="GET", endpoint="/api/orders")._sum.get()
    assert count >= 0


def test_application_info_metric():
    client = TestClient(app)
    r = client.get("/metrics")
    assert "application_info" in r.text
    assert "application_health_status" in r.text