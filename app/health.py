"""Health check logic for liveness and readiness."""

from __future__ import annotations

import time
from typing import Dict, Any

from app.config import settings


def liveness() -> Dict[str, Any]:
    """Liveness: is the process alive and able to serve?"""
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.app_version,
        "timestamp": time.time(),
    }


def readiness() -> Dict[str, Any]:
    """Readiness: are required dependencies available?"""
    checks: Dict[str, bool] = {}
    # Example dependency checks (extend as needed)
    checks["config_loaded"] = bool(settings.app_name)
    checks["metrics_registered"] = True

    ready = all(checks.values())
    return {
        "status": "ready" if ready else "not_ready",
        "ready": ready,
        "checks": checks,
        "timestamp": time.time(),
    }