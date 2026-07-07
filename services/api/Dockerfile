# Multi-stage build for the API service.
# Build context must be the REPOSITORY ROOT so the whole workspace is available:
#   docker build -f services/api/Dockerfile -t myproj-api .
# (docker-compose.yml already sets the context to the root.)

FROM python:3.12-slim AS builder

# uv binary from the official distroless image.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=0

WORKDIR /app

# Copy the manifests needed to resolve just this service + its workspace deps.
COPY pyproject.toml uv.lock ./
COPY packages/ packages/
COPY services/api/ services/api/

# Install only the api package (and its workspace deps), no dev group.
RUN uv sync --frozen --no-dev --package myproj-api


FROM python:3.12-slim AS runtime

# Run as a non-root user.
RUN useradd --create-home --uid 10001 appuser

WORKDIR /app
COPY --from=builder --chown=appuser:appuser /app /app

ENV PATH="/app/.venv/bin:$PATH"
USER appuser
EXPOSE 8000

CMD ["myproj-api"]
