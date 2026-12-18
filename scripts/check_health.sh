#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:8000}"

echo "Checking $BASE_URL/healthz ..."
code=$(curl -s -o /tmp/healthz.json -w "%{http_code}" "$BASE_URL/healthz")
echo "HTTP $code"
cat /tmp/healthz.json
echo
if [ "$code" != "200" ]; then
  echo "FAIL: healthz not 200"
  exit 1
fi

echo "Checking $BASE_URL/readyz ..."
code=$(curl -s -o /tmp/readyz.json -w "%{http_code}" "$BASE_URL/readyz")
echo "HTTP $code"
cat /tmp/readyz.json
echo
if [ "$code" != "200" ]; then
  echo "FAIL: readyz not 200"
  exit 1
fi

echo "Checking $BASE_URL/metrics ..."
code=$(curl -s -o /tmp/metrics.txt -w "%{http_code}" "$BASE_URL/metrics")
echo "HTTP $code"
if [ "$code" != "200" ]; then
  echo "FAIL: metrics not 200"
  exit 1
fi
if ! grep -q "http_requests_total" /tmp/metrics.txt; then
  echo "FAIL: http_requests_total not found in metrics"
  exit 1
fi
echo "All health checks passed."