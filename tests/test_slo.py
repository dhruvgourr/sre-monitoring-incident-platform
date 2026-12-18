import pytest

from app.slo import availability_sli, error_rate, error_budget, to_dict


def test_availability_sli():
    assert availability_sli(99, 100) == 99.0
    assert availability_sli(0, 0) == 100.0


def test_error_rate():
    assert error_rate(1, 100) == 1.0
    assert error_rate(0, 0) == 0.0


def test_error_budget_within():
    r = error_budget(99.9, 9999, 10000)
    assert r.slo_status == "within_budget"
    assert r.error_budget_remaining_percent > 0


def test_error_budget_exhausted():
    r = error_budget(99.9, 900, 1000)
    assert r.slo_status in ("budget_warning", "budget_exhausted")


def test_error_budget_validation():
    with pytest.raises(ValueError):
        error_budget(99.9, 1001, 1000)
    with pytest.raises(ValueError):
        error_budget(0, 10, 10)
    with pytest.raises(ValueError):
        error_budget(99.9, -1, 10)


def test_to_dict():
    r = error_budget(99.9, 999, 1000)
    d = to_dict(r)
    assert "slo_status" in d
    assert "error_budget_remaining_percent" in d