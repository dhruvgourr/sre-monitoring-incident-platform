# Troubleshooting

## Port already in use

Change the host port in docker-compose.yml or stop the conflicting process.

## Prometheus target down

Ensure the app container is healthy: `docker compose ps`. Check scrape config hostname matches service name.

## Grafana dashboard not loading

Check provisioning mounts and that the JSON is valid. Restart Grafana: `docker compose restart grafana`.

## Alertmanager cannot reach receiver

The default receiver points to host.docker.internal:8080. Run `scripts/webhook_receiver.py` on the host, or update alertmanager.yml.

## Tests fail to import app

Run pytest from the project root so `app` is importable.