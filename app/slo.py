"""SLI, SLO and error budget calculations."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class ErrorBudgetResult:
    slo_target: float
    observed_availability: float
    error_budget_allowance_percent: float
    error_budget_consumed_percent: float
    error_budget_remaining_percent: float
    slo_status: str
    total_requests: int
    failed_requests: int


def availability_sli(successful: int, total: int) -> float:
    """Availability SLI as a percentage (0-100)."""
    if total <= 0:
        return 100.0
    return (successful / total) * 100.0


def error_rate(failed: int, total: int) -> float:
    """Error rate as a percentage (0-100)."""
    if total <= 0:
        return 0.0
    return (failed / total) * 100.0


def successful_request_ratio(successful: int, total: int) -> float:
    return availability_sli(successful, total)


def error_budget(
    slo_target: float,
    successful: int,
    total: int,
) -> ErrorBudgetResult:
    """Compute error budget for a given SLO target (percentage, e.g. 99.9)."""
    if total < 0 or successful < 0:
        raise ValueError("counts must be non-negative")
    if successful > total:
        raise ValueError("successful requests cannot exceed total requests")
    if not (0 < slo_target <= 100):
        raise ValueError("slo_target must be between 0 and 100")

    observed = availability_sli(successful, total)
    allowance = 100.0 - slo_target  # allowed failure percentage
    consumed_failures = total - successful
    allowed_failures = (allowance / 100.0) * total if total > 0 else 0.0

    if allowed_failures > 0:
        consumed_pct = (consumed_failures / allowed_failures) * 100.0
    else:
        consumed_pct = 100.0 if consumed_failures > 0 else 0.0

    remaining_pct = max(0.0, 100.0 - consumed_pct)

    if observed >= slo_target:
        status = "within_budget"
    elif remaining_pct > 0:
        status = "budget_warning"
    else:
        status = "budget_exhausted"

    return ErrorBudgetResult(
        slo_target=slo_target,
        observed_availability=round(observed, 4),
        error_budget_allowance_percent=round(allowance, 4),
        error_budget_consumed_percent=round(consumed_pct, 4),
        error_budget_remaining_percent=round(remaining_pct, 4),
        slo_status=status,
        total_requests=total,
        failed_requests=total - successful,
    )


def to_dict(result: ErrorBudgetResult) -> Dict[str, Any]:
    return {
        "slo_target": result.slo_target,
        "observed_availability": result.observed_availability,
        "error_budget_allowance_percent": result.error_budget_allowance_percent,
        "error_budget_consumed_percent": result.error_budget_consumed_percent,
        "error_budget_remaining_percent": result.error_budget_remaining_percent,
        "slo_status": result.slo_status,
        "total_requests": result.total_requests,
        "failed_requests": result.failed_requests,
    }