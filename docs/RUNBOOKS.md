# Runbooks

## Application Down

1. `docker compose ps` - check container state.
2. `docker compose logs app` - check application logs.
3. Restart: `docker compose restart app`.
4. Verify: `curl http://localhost:8000/healthz`.

## High Error Rate

1. Check Grafana error panel.
2. Review recent deployments.
3. Check application logs for stack traces.
4. If needed, roll back to previous image.

## High Latency

1. Check p95/p99 panels.
2. Identify slow endpoint from logs.
3. Check resource usage (`docker stats`).
4. Scale or optimize.

## Recovery Verification

1. Health endpoint returns 200.
2. Error rate returns below threshold.
3. Latency returns below SLO.
4. Alert resolves in Alertmanager.