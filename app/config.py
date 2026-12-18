"""Application configuration loaded from environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "sre-monitoring-platform")
    app_version: str = os.getenv("APP_VERSION", "1.0.0")
    app_env: str = os.getenv("APP_ENV", "development")
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "8000"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    ready_check_timeout: float = float(os.getenv("READY_CHECK_TIMEOUT", "2.0"))
    slow_request_min_seconds: float = float(os.getenv("SLOW_REQUEST_MIN_SECONDS", "1.0"))
    slow_request_max_seconds: float = float(os.getenv("SLOW_REQUEST_MAX_SECONDS", "3.0"))
    error_budget_slo: float = float(os.getenv("ERROR_BUDGET_SLO", "99.9"))


settings = Settings()