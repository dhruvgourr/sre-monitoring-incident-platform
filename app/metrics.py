"""Prometheus metrics definitions for the application."""

from __future__ import annotations

from prometheus_client import (
    Counter,
    Gauge,
    Histogram,
    Info,
    generate_latest,
    CONTENT_TYPE_LATEST,
)

# Application info (static labels only - low cardinality)
application_info = Info(
    "application_info",
    "Application build and runtime information",
)

# Health status gauge: 1 = healthy, 0 = unhealthy
application_health_status = Gauge(
    "application_health_status",
    "Application health status (1 = healthy, 0 = unhealthy)",
)

# HTTP request counters
http_requests_total = Counter(
    "http_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status_code"],
)

http_errors_total = Counter(
    "http_errors_total",
    "Total number of HTTP errors",
    ["method", "endpoint", "status_code", "error_type"],
)

# In-progress requests gauge
http_requests_in_progress = Gauge(
    "http_requests_in_progress",
    "Number of HTTP requests currently in progress",
    ["method", "endpoint"],
)

# Request duration histogram
http_request_duration_seconds = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "endpoint"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0),
)

# Readiness gauge
application_ready = Gauge(
    "application_ready",
    "Application readiness status (1 = ready, 0 = not ready)",
)


def get_metrics_output() -> bytes:
    """Return the latest metrics in Prometheus text format."""
    return generate_latest()


def get_metrics_content_type() -> str:
    return CONTENT_TYPE_LATEST


def set_application_info(version: str, environment: str) -> None:
    application_info.info({"version": version, "environment": environment})


def set_health_status(healthy: bool) -> None:
    application_health_status.set(1 if healthy else 0)


def set_ready(ready: bool) -> None:
    application_ready.set(1 if ready else 0)