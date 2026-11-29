# Application development guidance

This repository is the official, maintained Titanspan application skeleton.
Keep it runnable, conventional, and focused on application code.

## Project boundaries

- Titanspan is an async-first Python framework for agentic applications,
  stateful workflows, orchestration, and concurrent data processing.
- Prefer mature dependencies and the framework's composition APIs. Delegate
  infrastructure, adapt its public APIs, compose application behavior, and
  extend only for a demonstrated need.
- This skeleton is the practical reference application for framework APIs.
  Keep examples tied to working application behavior.
- Do not add infrastructure that belongs to a mature dependency or an
  unimplemented framework component.
- Keep the framework dependency pinned to the exact verified Git revision in
  `pyproject.toml` and `uv.lock` until framework releases are available.

## Application structure

- `bootstrap/app.py` is the canonical composition root.
- `config/settings.py` owns application-specific environment settings.
- `app/providers/` declares application-owned Dishka providers.
- `app/services/` contains small examples of application business logic.
- `routes/web.py` uses FastAPI for HTTP endpoints.
- `storage/` contains runtime files; never commit credentials or generated
  data.
- `tests/unit/` and `tests/integration/` verify application behavior and
  real framework integration.
- Keep `public/assets/` limited to public branding and static assets.

## Engineering standards

- Support Python 3.12 and newer versions listed in CI.
- Use uv for dependency management, locking, environments, and builds.
- Keep Ruff formatting and linting, strict Pyright, and meaningful tests.
- Use absolute imports, explicit types, and multiline Google-style docstrings.
- Keep Python source within 80 columns.
- Update the lockfile whenever dependency metadata or the framework revision
  changes.
- Never commit `.env`, credentials, private data, or generated artifacts.
- Update this README when application behavior or setup commands change.

## Development commands

- `make setup` installs locked dependencies and creates `.env` if absent.
- `make dev` starts the ASGI application.
- `make test` runs unit and integration tests.
- `make check` runs lint, formatting, syntax, types, and tests.
- `make ci` runs the complete local check, build, and container verification.

Keep changes focused and run the relevant checks before proposing them.
