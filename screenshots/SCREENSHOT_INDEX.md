# Screenshot Index

All images below are **genuine browser captures** taken from the running local
environment with the browser's screenshot tool. Rendered representations of
terminal or diagram output (the former 01, 02 and 15) were removed so the
evidence is not misleading; their content is available as command output or in
the docs instead.

| # | File | Description | Type |
|---|---|---|---|
| 3 | 03-healthz.png | FastAPI `/healthz` liveness response | Genuine browser capture |
| 4 | 04-metrics.png | FastAPI `/metrics` Prometheus exposition | Genuine browser capture |
| 5 | 05-prometheus-targets.png | Prometheus targets, all UP | Genuine browser capture |
| 6 | 06-prometheus-query.png | Prometheus query results (`up`) | Genuine browser capture |
| 7 | 07-grafana-dashboard.png | Grafana SRE dashboard (top panels) | Genuine browser capture |
| 8 | 08-grafana-request-rate.png | Grafana request rate panel | Genuine browser capture |
| 9 | 09-grafana-error-rate.png | Grafana error rate / error percentage panel | Genuine browser capture |
| 10 | 10-grafana-latency.png | Grafana latency panel (p50) | Genuine browser capture |
| 11 | 11-alert-rules.png | Prometheus alert rules loaded (inactive state) | Genuine browser capture |
| 12 | 12-alert-firing.png | `ApplicationDown` alert firing after stopping the app | Genuine browser capture |
| 13 | 13-failure-simulation.png | `/api/orders?fail=true` simulated 500 response | Genuine browser capture |
| 14 | 14-recovery.png | `/api/status` after recovery | Genuine browser capture |
| 16 | 16-github-actions.png | GitHub Actions `ci.yml` run (success) | Genuine browser capture |

## Removed (were rendered representations, not browser captures)

| # | Former file | Reason removed |
|---|---|---|
| 1 | 01-architecture.png | Rendered ASCII architecture diagram. See `docs/ARCHITECTURE.md`. |
| 2 | 02-docker-compose.png | Rendered `docker compose ps` output. Run `docker compose ps` to verify. |
| 15 | 15-tests.png | Rendered test output. Run `python -m pytest -q` to verify (24 passed). |


Screenshots are captured from the running environment. If a screenshot is missing, the evidence was not captured and is noted as a limitation.