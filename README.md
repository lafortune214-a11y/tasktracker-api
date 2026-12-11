# TaskTracker API

A small REST service that manages a to-do list. It is the running project of
**SWE 3402 — DevOps Laboratory** (SEAS): across the eight practical works it
grows from this skeleton into a tested, containerised, continuously deployed
and monitored service.

## Team

| Role | Name | GitHub |
|---|---|---|
| Partner A | *your name* | `@your-handle` |
| Partner B | *your name* | `@your-handle` |

## Requirements

Ubuntu 22.04+ (native or WSL2), Python 3.12, `make`, Git, Docker Engine.
Run `scripts/check_toolbox.sh` to verify your toolbox.

## Install and run

```bash
./setup.sh              # create .venv and install the dependencies
make install            # the same, plus the development dependencies
make run                # start the development server on :5000
```

```bash
curl -s localhost:5000/health
curl -s -X POST localhost:5000/tasks \
     -H 'Content-Type: application/json' -d '{"title":"write TP1 report"}'
curl -s localhost:5000/tasks
curl -s -X PATCH localhost:5000/tasks/1/complete
```

## Make targets

| Target | What it does |
|---|---|
| `make help` | list the targets |
| `make install` | create `.venv`, install runtime and development dependencies |
| `make run` | start the development server |
| `make test` | run the test suite (from TP3) |
| `make lint` | ruff and black in check mode (from TP3) |
| `make format` | rewrite the files to the house style (from TP3) |
| `make clean` | remove the virtual environment and the caches |

## API

| Method | Path | Description |
|---|---|---|
| `GET` | `/health` | status and version |
| `GET` | `/tasks` | list all tasks |
| `GET` | `/tasks?done=true` | list completed tasks |
| `GET` | `/tasks?done=false` | list incomplete tasks |
| `POST` | `/tasks` | create a task (`{"title": "..."}`) |
| `PATCH` | `/tasks/<id>/complete` | mark a task as done |
| `DELETE` | `/tasks/<id>` | delete a task |

## Layout

```
app/           the Flask application (factory + blueprints)
tests/         the test suite (from TP3)
scripts/       helper scripts
docs/reports/  your lab reports, one Markdown file per TP
```

## Licence

Coursework. Not for production use.
# TaskTracker API

[![CI](https://github.com/lafortune214-a11y/tasktracker-api/actions/workflows/ci.yml/badge.svg)](https://github.com/lafortune214-a11y/tasktracker-api/actions/workflows/ci.yml)

## Overview

TaskTracker API is a Flask-based REST API for managing tasks. It allows users to create, retrieve, update, and delete tasks.

## Technologies Used

- Python
- Flask
- SQLite
- Pytest
- Git and GitHub
- GitHub Actions

## Features

- Create and manage tasks.
- Retrieve tasks.
- Filter tasks by completion status.
- Delete tasks.
- Automated testing and code quality checks.
- Security scanning using Bandit and pip-audit.

## Installation

Clone the repository:

```bash
git clone https://github.com/lafortune214-a11y/tasktracker-api.git
cd tasktracker-api
```

Create and activate a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt -r requirements-dev.txt
```

## Running the Application

```bash
flask --app app run --debug
```

## Running Tests

```bash
make test
```

## Code Quality and Security

```bash
make lint
make sast
make audit
make ci
```

## Continuous Integration

GitHub Actions automatically runs:

- Code quality checks using Ruff and Black.
- Tests with Python 3.11 and 3.12.
- Coverage reporting and artifact uploads.
- Static Application Security Testing (Bandit).
- Software Composition Analysis (pip-audit).

Dependabot checks Python dependencies and GitHub Actions for updates.
