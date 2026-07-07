# Multi-stage build for the worker service.
# Build context must be the REPOSITORY ROOT:
#   docker build -f services/worker/Dockerfile -t myproj-worker .

FROM python:3.12-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=0

WORKDIR /app

COPY pyproject.toml uv.lock ./
COPY packages/ packages/
COPY services/worker/ services/worker/

RUN uv sync --frozen --no-dev --package myproj-worker


FROM python:3.12-slim AS runtime

RUN useradd --create-home --uid 10001 appuser

WORKDIR /app
COPY --from=builder --chown=appuser:appuser /app /app

ENV PATH="/app/.venv/bin:$PATH"
USER appuser

CMD ["myproj-worker"]
