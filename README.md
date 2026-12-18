# SRE Monitoring & Incident Management Platform

An end-to-end Site Reliability Engineering project demonstrating Python application monitoring, Prometheus metrics, Grafana dashboards, Alertmanager notifications, SLI/SLO tracking, error budgets, incident simulation, Docker Compose, and automated CI/CD.

## Project Objectives

Build a complete monitoring and incident management environment demonstrating application monitoring, infrastructure monitoring, metrics collection, centralized observability, alerting, incident detection, RCA, SLIs, SLOs, error budgets, automated health checks, APM, failure simulation, automated testing, runbooks, dashboards, and container orchestration.

## Architecture

See docs/ARCHITECTURE.md. Diagram:

```
                    USERS
                      |
                      v
                FASTAPI APPLICATION
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       Health      API Routes   Metrics
       Checks      /api/*       /metrics
          |           |           |
          +-----------+-----------+
                      |
                      v
                 PROMETHEUS
                      |
           +----------+----------+
           |                     |
           v                     v
       GRAFANA              ALERT RULES
                                  |
                                  v
                             ALERTMANAGER
                                  |
                                  v
                         INCIDENT NOTIFICATIONS
```

## Technology Stack

- Python 3.12+, FastAPI, Uvicorn, Prometheus Python Client, Pydantic
- Prometheus, Grafana, Alertmanager, PromQL
- Docker, Docker Compose
- Linux, Bash, Python automation, YAML
- Pytest, FastAPI TestClient
- Git, GitHub, GitHub Actions

## Features

- FastAPI app with health, readiness, metrics, and sample APIs.
- Prometheus metrics: counters, gauges, histograms.
- Alert rules for downtime, error rate, latency, volume, readiness.
- Grafana dashboard auto-provisioned.
- SLI/SLO and error budget calculator.
- Incident simulation scripts.
- Automated tests (unit, integration).
- CI/CD with GitHub Actions.

## Repository Structure

```
sre-monitoring-incident-platform/
├── app/
├── monitoring/
├── scripts/
├── tests/
├── docs/
├── screenshots/
├── .github/workflows/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
├── Makefile
├── README.md
└── LICENSE
```

## Prerequisites

- Docker and Docker Compose
- Python 3.12+
- Git

## Installation

```bash
git clone https://github.com/<your-user>/sre-monitoring-incident-platform.git
cd sre-monitoring-incident-platform
cp .env.example .env
python -m pip install -r requirements.txt
```

## Docker Compose Startup

```bash
docker compose up -d --build
```

Shutdown:

```bash
docker compose down
```

Optional cleanup (deletes persistent data):

```bash
docker compose down -v
```

## Service URLs and Ports

| Service | URL |
|---|---|
| FastAPI app | http://localhost:8000 |
| FastAPI docs | http://localhost:8000/docs |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 (admin/admin) |
| Alertmanager | http://localhost:9093 |

## API Endpoints

- `GET /healthz` - liveness
- `GET /readyz` - readiness
- `GET /metrics` - Prometheus metrics
- `GET /api/orders` - sample orders (`?fail=true` simulates 500)
- `GET /api/slow` - slow request simulation
- `GET /api/status` - status and request stats
- `GET /api/slo` - error budget calculation

## Prometheus Configuration

See monitoring/prometheus/prometheus.yml. Scrapes app and itself; evaluates alert_rules.yml.

## Grafana Dashboard

Auto-provisioned from monitoring/grafana. Panels: total requests, request rate, 2xx/4xx/5xx, error %, p50/p95/p99 latency, in-progress, availability, health.

## Alerting Configuration

Alerts: ApplicationDown, ApplicationNotReady, HighHTTPErrorRate, HighRequestLatency, HighRequestVolume. See monitoring/prometheus/alert_rules.yml. Alertmanager routes to a configurable webhook (default host.docker.internal:8080). Do not hardcode secrets; use env vars.

## SLI/SLO Explanation

See docs/SRE_CONCEPTS.md. Availability SLI, error rate, latency. SLOs: 99.9% availability, 99.9% success, 95% under 500ms.

## Error Budget Explanation

Error budget = 100% - SLO. Run:

```bash
python scripts/calculate_error_budget.py --slo 99.9 --successful 999 --total 1000
```

Or use `/api/slo`.

## Failure Simulation

```bash
bash scripts/run_incident_simulation.sh
```

Generates normal traffic, 500s, slow requests, high volume, and verifies recovery.

## Testing

```bash
python -m pytest -q
```

Integration tests validate Prometheus config, alert rules, Alertmanager config, Docker Compose, dashboard JSON, and pinned deps.

## Screenshot Gallery

See screenshots/SCREENSHOT_INDEX.md.

## Troubleshooting

See docs/TROUBLESHOOTING.md.

## Known Limitations

- In-memory request stats reset on restart.
- Single-instance (no HA).
- Webhook receiver not included as a service (run scripts/webhook_receiver.py).
- Screenshots must be captured from a running environment.

## Future Improvements

- Distributed tracing (OpenTelemetry).
- Log aggregation (Loki).
- Multi-instance HA.
- Persistent SLI windows via Prometheus recording rules.

## How This Project Demonstrates SRE Skills

- Observability: metrics, dashboards, alerting.
- Reliability: health checks, SLOs, error budgets.
- Incident management: simulation, runbooks, RCA.
- Automation: CI/CD, scripts, Docker Compose.

## Interview Preparation

- **Why Prometheus?** Pull-based metrics, PromQL, alerting integration, CNCF standard.
- **Why Grafana?** Visualization, provisioning, multi-datasource.
- **Why Alertmanager?** Routing, grouping, inhibition, silencing.
- **Monitoring vs observability:** monitoring tracks known metrics; observability enables exploring unknown failures via metrics/logs/traces.
- **SLI vs SLO vs SLA:** SLI is measurement, SLO is target, SLA is contract with consequences.
- **Error budget:** allowed failures before SLO breach.
- **Incident:** unplanned degradation affecting users.
- **RCA:** process to find underlying cause.
- **p95 latency:** 95th percentile response time.
- **Investigating HTTP 500:** check logs, recent deploys, downstream deps, metrics.
- **Troubleshooting unavailable service:** health checks, container status, logs, network.
- **Designing highly available systems:** redundancy, health checks, graceful degradation, SLOs.

## License

MIT (see LICENSE).