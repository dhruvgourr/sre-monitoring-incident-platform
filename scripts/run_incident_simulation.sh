#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:8000}"
PYTHON="${PYTHON:-python3}"

echo "=== SRE Incident Simulation ==="
echo "Base URL: $BASE_URL"
echo

echo "[1] Normal traffic"
$PYTHON scripts/generate_load.py --base-url "$BASE_URL" --requests 50 --concurrency 5
echo

echo "[2] Simulated HTTP 500 errors (fail=true)"
for i in $(seq 1 20); do
  curl -s -o /dev/null -w "%{http_code}\n" "$BASE_URL/api/orders?fail=true"
done
echo

echo "[3] Slow requests (latency simulation)"
$PYTHON scripts/generate_load.py --base-url "$BASE_URL" --requests 20 --concurrency 4 --slow
echo

echo "[4] High volume burst"
$PYTHON scripts/generate_load.py --base-url "$BASE_URL" --requests 200 --concurrency 20
echo

echo "[5] Verify recovery - normal request"
curl -s "$BASE_URL/healthz"
echo
curl -s "$BASE_URL/api/status"
echo

echo "=== Simulation complete ==="
echo "Expected alerts:"
echo "  - HighHTTPErrorRate: may fire if 5xx ratio exceeds 5% over 5m window"
echo "  - HighRequestLatency: may fire if p95 > 500ms"
echo "  - HighRequestVolume: may fire if rate > 50 rps"
echo "Check Prometheus: http://localhost:9090/alerts"
echo "Check Alertmanager: http://localhost:9093"