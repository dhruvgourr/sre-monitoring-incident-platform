# Architecture

## Overview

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

## Components

- **FastAPI application** (`app/`): serves health, API, and Prometheus metrics.
- **Prometheus**: scrapes the application and evaluates alert rules.
- **Grafana**: visualizes metrics via provisioned dashboards.
- **Alertmanager**: routes alerts to configured receivers.

## Networking

All services run on a shared Docker Compose network. Service names are used as hostnames:

- `app:8000`
- `prometheus:9090`
- `grafana:3000`
- `alertmanager:9093`

## Data flow

1. User requests hit the FastAPI app.
2. Middleware records request count, duration, in-progress gauge, and errors.
3. Prometheus scrapes `/metrics` every 5s.
4. Alert rules are evaluated every 15s.
5. Firing alerts are sent to Alertmanager, which routes them to receivers.
6. Grafana queries Prometheus and renders dashboards.