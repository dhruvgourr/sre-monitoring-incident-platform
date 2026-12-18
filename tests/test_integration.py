import json
import os
import subprocess
import sys

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _p(*parts):
    return os.path.join(BASE, *parts)


def test_prometheus_config_valid_yaml():
    with open(_p("monitoring", "prometheus", "prometheus.yml")) as f:
        data = yaml.safe_load(f)
    assert "scrape_configs" in data
    assert any(t["job_name"] == "sre-app" for t in data["scrape_configs"])


def test_alert_rules_valid_yaml():
    with open(_p("monitoring", "prometheus", "alert_rules.yml")) as f:
        data = yaml.safe_load(f)
    assert "groups" in data
    alert_names = []
    for g in data["groups"]:
        for r in g["rules"]:
            alert_names.append(r["alert"])
    assert "ApplicationDown" in alert_names
    assert "HighHTTPErrorRate" in alert_names
    assert "HighRequestLatency" in alert_names


def test_alertmanager_config_valid_yaml():
    with open(_p("monitoring", "alertmanager", "alertmanager.yml")) as f:
        data = yaml.safe_load(f)
    assert "route" in data
    assert "receivers" in data


def test_docker_compose_valid():
    try:
        result = subprocess.run(
            ["docker", "compose", "config"],
            cwd=BASE,
            capture_output=True,
            text=True,
            timeout=120,
        )
    except FileNotFoundError:
        import pytest

        pytest.skip("docker not available")
    assert result.returncode == 0, result.stderr


def test_grafana_dashboard_valid_json():
    with open(_p("monitoring", "grafana", "dashboards", "sre-dashboard.json")) as f:
        data = json.load(f)
    assert "panels" in data
    assert len(data["panels"]) >= 10


def test_requirements_pinned():
    with open(_p("requirements.txt")) as f:
        lines = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    for line in lines:
        assert "==" in line, f"Unpinned dependency: {line}"