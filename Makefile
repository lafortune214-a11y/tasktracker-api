.PHONY: help install run test lint format lock build sast audit ci image up down logs scan clean

IMAGE ?= tasktracker-api
TAG ?= dev
PY  := .venv/bin/python
PIP := .venv/bin/pip

help: ## show this help
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "} {printf "  %-10s %s\n", $$1, $$2}'

install: ## install dependencies and the project
	test -d .venv || python3.12 -m venv .venv
	$(PIP) install --quiet --upgrade pip
	$(PIP) install --quiet -r requirements.txt -r requirements-dev.txt
	$(PIP) install -e .

run: ## start the development server
	.venv/bin/flask --app app run --debug

test: ## run tests with an 80 percent coverage gate
	$(PY) -m pytest -q --cov=app --cov-report=term-missing --cov-fail-under=80

lint: ## run static quality checks
	.venv/bin/ruff check app tests
	.venv/bin/black --check app tests

format: ## format source and tests
	.venv/bin/black app tests
	.venv/bin/ruff check --fix app tests

lock: ## compile pinned dependency files
	.venv/bin/pip-compile --strip-extras -o requirements.txt requirements.in
	.venv/bin/pip-compile --strip-extras -o requirements-dev.txt requirements-dev.in

build: lint test ## check quality and build a wheel
	rm -rf dist build *.egg-info
	$(PY) -m build --wheel
	ls -l dist/

sast: ## scan application source code for security issues
	.venv/bin/bandit -r app -ll

audit: ## audit runtime dependencies for known vulnerabilities
	.venv/bin/pip-audit -r requirements.txt

ci: lint test sast audit ## run all local CI checks

image: ## build the production Docker image
	docker build --build-arg APP_VERSION=$(TAG) -t $(IMAGE):$(TAG) .

up: ## start the Docker Compose stack in the background
	docker compose -f compose.yaml up -d --build

down: ## stop the Docker Compose stack but keep the volume
	docker compose -f compose.yaml down

logs: ## follow the API service logs
	docker compose -f compose.yaml logs -f api

scan: ## scan the Docker image for HIGH and CRITICAL vulnerabilities
	trivy image --severity HIGH,CRITICAL $(IMAGE):$(TAG)
clean: ## remove virtual environment, caches and build output
	rm -rf .venv .pytest_cache .ruff_cache .coverage coverage.xml dist build *.egg-info
	find . -name __pycache__ -type d -exec rm -rf {} +
