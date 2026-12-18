# Incident Response

## Severity

- **Critical**: service down or high error rate. Immediate response.
- **Warning**: degraded performance or readiness issues.

## Steps

1. Detect: alert fires in Prometheus/Alertmanager.
2. Acknowledge: on-call acknowledges the alert.
3. Investigate: check Grafana dashboards, application logs, and /healthz, /readyz.
4. Mitigate: restart service, roll back, or apply fix.
5. Recover: verify health checks and metrics return to normal.
6. Document: write post-incident review and update runbooks.

## Communication

- Notify stakeholders of impact and ETA.
- Provide status updates until resolution.