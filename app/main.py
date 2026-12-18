"""FastAPI application entrypoint."""

from __future__ import annotations

import logging
import asyncio
import random
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Response, Query
from fastapi.responses import JSONResponse, PlainTextResponse
from starlette.middleware.base import BaseHTTPMiddleware

from app.config import settings
from app.health import liveness, readiness
from app.metrics import (
    http_requests_total,
    http_request_duration_seconds,
    http_requests_in_progress,
    http_errors_total,
    get_metrics_output,
    get_metrics_content_type,
    set_application_info,
    set_health_status,
    set_ready,
)
from app.slo import availability_sli, error_rate

logging.basicConfig(
    level=getattr(logging, settings.log_level.upper(), logging.INFO),
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger("sre-platform")

# In-memory counters for SLI reporting
_request_stats = {"total": 0, "success": 0, "failed": 0}


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting %s v%s", settings.app_name, settings.app_version)
    set_application_info(settings.app_version, settings.app_env)
    set_health_status(True)
    set_ready(True)
    yield
    logger.info("Shutting down %s", settings.app_name)
    set_health_status(False)
    set_ready(False)


app = FastAPI(
    title="SRE Monitoring & Incident Management Platform",
    version=settings.app_version,
    lifespan=lifespan,
)


class MetricsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Normalize endpoint path to avoid high cardinality
        path = request.url.path
        method = request.method
        # Group dynamic-ish paths under their base
        endpoint = _normalize_path(path)

        http_requests_in_progress.labels(method=method, endpoint=endpoint).inc()
        start = time.perf_counter()
        status_code = 500
        try:
            response = await call_next(request)
            status_code = response.status_code
            return response
        except Exception as exc:
            logger.exception("Unhandled exception: %s", exc)
            status_code = 500
            return JSONResponse({"detail": "Internal server error"}, status_code=500)
        finally:
            duration = time.perf_counter() - start
            http_request_duration_seconds.labels(method=method, endpoint=endpoint).observe(duration)
            http_requests_total.labels(method=method, endpoint=endpoint, status_code=str(status_code)).inc()
            http_requests_in_progress.labels(method=method, endpoint=endpoint).dec()
            # Track errors
            if status_code >= 400:
                err_type = "client" if status_code < 500 else "server"
                http_errors_total.labels(
                    method=method, endpoint=endpoint, status_code=str(status_code), error_type=err_type
                ).inc()
            # Update in-memory stats
            _request_stats["total"] += 1
            if status_code < 400:
                _request_stats["success"] += 1
            else:
                _request_stats["failed"] += 1


def _normalize_path(path: str) -> str:
    # Keep a small fixed set of endpoints; collapse others
    known = {"/healthz", "/readyz", "/metrics", "/api/orders", "/api/slow", "/api/status"}
    if path in known:
        return path
    if path.startswith("/api/orders"):
        return "/api/orders"
    return path


app.add_middleware(MetricsMiddleware)


@app.get("/healthz")
async def healthz():
    return liveness()


@app.get("/readyz")
async def readyz():
    result = readiness()
    if not result["ready"]:
        return JSONResponse(result, status_code=503)
    return result


@app.get("/metrics")
async def metrics():
    return PlainTextResponse(get_metrics_output().decode("utf-8"), media_type=get_metrics_content_type())


@app.get("/api/orders")
async def orders(fail: bool = Query(False)):
    if fail:
        logger.warning("Simulated failure requested")
        return JSONResponse({"error": "simulated failure"}, status_code=500)
    return {
        "orders": [
            {"id": 1, "item": "widget", "quantity": 2, "status": "shipped"},
            {"id": 2, "item": "gadget", "quantity": 1, "status": "processing"},
        ],
        "count": 2,
    }


@app.get("/api/slow")
async def slow():
    delay = random.uniform(settings.slow_request_min_seconds, settings.slow_request_max_seconds)
    await asyncio.sleep(delay)
    return {"message": "slow request completed", "delay_seconds": round(delay, 3)}


@app.get("/api/status")
async def status():
    return {
        "service": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
        "health": "ok",
        "request_stats": {
            "total": _request_stats["total"],
            "success": _request_stats["success"],
            "failed": _request_stats["failed"],
            "availability_sli": round(availability_sli(_request_stats["success"], _request_stats["total"]), 4),
            "error_rate": round(error_rate(_request_stats["failed"], _request_stats["total"]), 4),
        },
    }


@app.get("/api/slo")
async def slo_endpoint(
    slo: float = Query(99.9),
    successful: int = Query(None),
    total: int = Query(None),
):
    from app.slo import error_budget, to_dict

    s = successful if successful is not None else _request_stats["success"]
    t = total if total is not None else _request_stats["total"]
    result = error_budget(slo, s, t)
    return to_dict(result)


@app.get("/")
async def root():
    return {"service": settings.app_name, "docs": "/docs", "health": "/healthz", "metrics": "/metrics"}