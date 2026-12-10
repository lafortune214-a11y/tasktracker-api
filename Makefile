.PHONY: help install run test lint format clean
PY  := .venv/bin/python
PIP := .venv/bin/pip

help:               ## show this help
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "} {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

install:            ## create the venv and install runtime + dev dependencies
	test -d .venv || python3.12 -m venv .venv
	$(PIP) install --quiet --upgrade pip
	$(PIP) install --quiet -r requirements.txt -r requirements-dev.txt

run:                ## start the development server
	.venv/bin/flask --app app run --debug

test:               ## run the test suite (TP3)
	$(PY) -m pytest -q

lint:               ## static checks (TP3)
	.venv/bin/ruff check app tests
	.venv/bin/black --check app tests

format:             ## rewrite files to the house style
	.venv/bin/black app tests
	.venv/bin/ruff check --fix app tests

clean:              ## remove the venv and all caches
	rm -rf .venv .pytest_cache .ruff_cache .coverage
	find . -name __pycache__ -type d -exec rm -rf {} +
