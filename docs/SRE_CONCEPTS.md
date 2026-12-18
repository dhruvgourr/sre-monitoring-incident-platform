# SRE Concepts

## Service Level Indicators (SLIs)

- **Availability SLI**: successful requests / total requests * 100.
- **Error rate**: failed requests / total requests * 100.
- **Latency**: p50, p95, p99 of request duration.

## Service Level Objectives (SLOs)

Example lab targets (not production claims):

- Availability SLO: 99.9%
- Successful request SLO: 99.9%
- Latency SLO: 95% of requests below 500 ms

## Error Budgets

Error budget = 100% - SLO. For 99.9%, the allowed failure rate is 0.1%.

The calculator reports:

- Target SLO
- Observed availability
- Error budget allowance
- Error budget consumed
- Remaining error budget
- SLO status (within_budget / budget_warning / budget_exhausted)

Assumptions and measurement window: counts are observed over the application's lifetime since start (in-memory). For production, use a fixed rolling window (e.g., 30 days) from Prometheus.

## Incident Management

Workflow:

1. Application failure occurs.
2. Metrics are collected by Prometheus.
3. Alert rules evaluate and fire.
4. Alertmanager routes the notification.
5. Engineer investigates using dashboards and logs.
6. Root cause is identified.
7. Recovery is performed.
8. Post-incident documentation is written.

Notifications are only claimed as delivered when the receiver confirms receipt.