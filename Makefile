.DEFAULT_GOAL := help
.PHONY: help install lock sync lint format format-check typecheck test check \
        run-api run-worker pre-commit docker-build clean

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

install: ## Create the venv and install all workspace members + dev deps
	uv sync

lock: ## Regenerate uv.lock
	uv lock

sync: ## Sync the venv to uv.lock
	uv sync --frozen

lint: ## Run ruff lint
	uv run ruff check .

format: ## Format with ruff
	uv run ruff format .

format-check: ## Check formatting without writing
	uv run ruff format --check .

typecheck: ## Run mypy
	uv run mypy .

test: ## Run the test suite
	uv run pytest

check: lint format-check typecheck test ## Run all checks (CI parity)

run-api: ## Run the FastAPI service (http://localhost:8000)
	uv run myproj-api

run-worker: ## Run the background worker (in-memory demo queue)
	uv run myproj-worker

pre-commit: ## Run all pre-commit hooks on all files
	uv run pre-commit run --all-files

docker-build: ## Build both service images (context = repo root)
	docker build -f services/api/Dockerfile -t myproj-api .
	docker build -f services/worker/Dockerfile -t myproj-worker .

clean: ## Remove caches and the virtualenv
	rm -rf .venv .pytest_cache .mypy_cache .ruff_cache
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
