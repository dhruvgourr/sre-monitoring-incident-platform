PYTHON ?= python
PIP ?= pip

.PHONY: install test test-unit test-integration run docker-up docker-down clean

install:
	$(PYTHON) -m pip install -r requirements.txt

test:
	$(PYTHON) -m pytest -q

test-unit:
	$(PYTHON) -m pytest tests/test_health.py tests/test_api.py tests/test_metrics.py tests/test_slo.py -q

test-integration:
	$(PYTHON) -m pytest tests/test_integration.py -q

run:
	$(PYTHON) -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

docker-up:
	docker compose up -d --build

docker-down:
	docker compose down

docker-clean:
	docker compose down -v

error-budget:
	$(PYTHON) scripts/calculate_error_budget.py --slo 99.9 --successful 999 --total 1000