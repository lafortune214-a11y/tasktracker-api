# TP5, Task 2 -- the production image of the TaskTracker API.
#
# Build it with:  make image        (or docker build -t tasktracker-api:dev .)
# Check it with:  ../verify.sh
#
# Requirements:
#   * Two stages: builder and runtime.
#   * Pinned slim base image (python:3.12-slim).
#   * Dependencies installed before application code.
#   * A non-root user (uid 1000).
#   * EXPOSE 8000 and HEALTHCHECK calling /health.
#   * Gunicorn as the entry point, binding 0.0.0.0:8000.
#   * APP_VERSION build argument exported as an environment variable.
#
# ---- Stage 1: builder -------------------------------------------------

FROM python:3.12-slim AS builder

WORKDIR /build

# TODO 1: Create virtual environment and install dependencies.
ENV VIRTUAL_ENV=/opt/venv
ENV PATH="/opt/venv/bin:$PATH"
ENV PIP_NO_CACHE_DIR=1

RUN python -m venv /opt/venv

COPY requirements.txt .
RUN pip install -r requirements.txt


# ---- Stage 2: runtime -------------------------------------------------

FROM python:3.12-slim AS runtime

# TODO 2: Declare application version and environment variables.
ARG APP_VERSION=0.1.0

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH" \
    APP_VERSION=${APP_VERSION} \
    LOG_LEVEL=INFO

# TODO 3: Create an unprivileged application user.
RUN useradd --uid 1000 --create-home --shell /bin/bash app

WORKDIR /home/app

# TODO 4: Copy virtual environment and application code.
COPY --from=builder --chown=app:app /opt/venv /opt/venv

COPY --chown=app:app app/ ./app/

# TODO 5: Configure user, port, health check and application startup.
USER app

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:create_app()"]
