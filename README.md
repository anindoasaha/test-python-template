# myproj — modular Python `uv` workspace template

A batteries-included starting point for a modular Python project, structured as a
[`uv` workspace](https://docs.astral.sh/uv/concepts/projects/workspaces/) (monorepo).

```
.
├── packages/          # reusable libraries (importable by anything)
│   ├── common/        # myproj.common  — shared utils (logging, settings)
│   └── example/       # myproj.example — example domain package (copy me)
└── services/          # deployable apps (depend on packages/)
    ├── api/           # myproj.api     — FastAPI HTTP service
    └── worker/        # myproj.worker  — broker-agnostic background worker
```

All members share the **`myproj`** [PEP 420 namespace](https://peps.python.org/pep-0420/),
so code reads naturally: `from myproj.common import get_logger`. Distributions are
named `myproj-common`, `myproj-example`, `myproj-api`, `myproj-worker`.

## Quick start

```bash
uv sync                 # create .venv and install all workspace members (editable)
make test               # run the test suite
make lint typecheck     # ruff + mypy
make run-api            # serve FastAPI on http://localhost:8000  (/health)
make run-worker         # run the background worker (in-memory demo queue)
```

`uv sync` resolves the whole workspace at once; `services/*` get the *local*
`packages/*` (not anything from PyPI) thanks to `[tool.uv.sources]` in the root
`pyproject.toml`.

## Adding a new package

1. Copy `packages/example` to `packages/<name>`.
2. In its `pyproject.toml` set `name = "myproj-<name>"`.
3. Rename `src/myproj/example/` → `src/myproj/<name>/`.
4. Depend on it from a service by adding `"myproj-<name>"` to that service's
   `dependencies`, and `myproj-<name> = { workspace = true }` to the root
   `[tool.uv.sources]`.
5. `uv sync`.

## Adding a new service

Copy `services/api` (HTTP) or `services/worker` (background) and repeat the steps
above. Each service has its own `[project.scripts]` entrypoint and `Dockerfile`.

### Plugging a real queue into the worker

`services/worker` ships a broker-agnostic `MessageConsumer` interface and an
`InMemoryConsumer` stub. To use a real broker, implement `MessageConsumer` for it
(e.g. Redis Streams, RabbitMQ/`aio-pika`, Kafka/`aiokafka`), add the broker client
to `services/worker/pyproject.toml`, and swap it into `main.py`. See the docstrings
in `consumer.py` and `main.py`.

## Renaming the template

`myproj` is a placeholder. To rebrand:

- rename every `src/myproj/` → `src/<newns>/` directory,
- replace `myproj-` distribution names and `[tool.uv.sources]` keys,
- replace `myproj.` imports and the `[project.scripts]` targets,
- update `known-first-party` in `ruff.toml` and `mypy_path` in `pyproject.toml`,
- then `uv lock && uv sync`.

## Tooling

| Concern      | Tool            | Command                  |
|--------------|-----------------|--------------------------|
| Lint         | Ruff            | `make lint`              |
| Format       | Ruff            | `make format`            |
| Type check   | mypy (strict)   | `make typecheck`         |
| Tests        | pytest          | `make test`              |
| Git hooks    | pre-commit      | `make pre-commit`        |
| Containers   | Docker Compose  | `docker compose build`   |

CI (GitHub Actions, `.github/workflows/ci.yml`) runs lint, format-check, type
check, and tests on every push/PR.
