# Application guidance

This repository is the official application skeleton for Titanspan. Keep it
conventional, runnable, and focused on application-owned code.

## Repository boundaries

- The framework distribution and import namespace are `titanspan`; its
  canonical repository is <https://github.com/titanspan/framework>.
- This project is named `titanspan-app` for local tooling. Do not publish it as
  the `titanspan` distribution or copy framework internals here.
- Consult <https://titanspan.github.io/framework/> and the exact framework
  revision in `uv.lock` before relying on a public API.
- Report skeleton defects in this repository. Report framework defects and
  feature requests to <https://github.com/titanspan/framework>.
- The framework is pre-alpha. Read its roadmap and the open
  [integration requirements](https://github.com/titanspan/titanspan/issues/1)
  before adopting unfinished components.

## Application structure

- `bootstrap/app.py` is the canonical application composition root. Preserve
  Foundation's lifecycle and add only app-owned providers or settings.
- `bootstrap/providers.py` lists app-owned provider types and creates fresh
  instances for hosts that explicitly compose them; native tests discover the
  declared provider entry points.
- `bootstrap/cache/` is reserved for generated framework bootstrap artifacts.
- `config/` contains trusted Titanspan configuration mappings. Map environment
  values explicitly through Titanspan's `env` helper and use accepted native
  keys only.
- `app/environment.py` converts numeric dotenv values into the integer and
  decimal types expected by strict native configuration contracts.
- `routes/web.py` and `routes/api.py` expose native
  `register_routes(router)` hooks. `routes/console.py` declares app commands
  discovered through the `titanspan.commands` entry point.
- `app/http/controllers/` contains HTTP actions; `app/services/` contains
  application business logic; `app/providers/` contains application-specific
  bindings and lifecycle behavior.
- `app/jobs/` contains trusted native Queue jobs with serializable payloads.
- Add `app/models/`, `database/` components, agents, tools, workflows, memory,
  or data-processing modules only when the pinned framework exposes the
  required native APIs. Do not add empty packages, mock engines, an app-owned
  ORM, or replacement infrastructure.
- `public/assets/` contains files explicitly served at `/assets`. Keep private
  application files under `storage/app/private/`; do not expose that directory.
- `storage/` is for local runtime files. Generated logs, caches, databases,
  credentials, and test artifacts must remain ignored.
- `tests/unit/` covers isolated application behavior. `tests/integration/`
  covers the real Framework and ASGI behavior.

## Framework ownership and current boundaries

Foundation automatically registers native providers. Do not register built-in
providers from application code. `AppServiceProvider` owns application
bindings; `AppQueueServiceProvider` extends the native Queue provider only to
register trusted application jobs.

The pinned framework revision provides infrastructure-free defaults for
in-memory Cache, local Filesystem, Argon2id Hashing, console Logging,
synchronous Queue execution, and local SQLite. The Database provider and
Console commands are native and automatic. Redis Cache and Redis or RabbitMQ
Queue connections may be selected when their optional driver integrations
are installed. Do not make those external services necessary to install or
start the application.

`config/database.py` maps `DB_CONNECTION` and `DB_DATABASE` into the native
Database configuration. The default SQLite file is
`database/titanspan.sqlite` and remains ignored. Use the native
`titanspan.database.Model`, `Schema`, `Migration`, `Model.factory()`, and
`Seeder` APIs; never add an app-owned ORM, engine, migration runner, or seeder
runtime. The sample User table and DatabaseSeeder are application-owned.

`RequestIdMiddleware` uses Titanspan's native `HttpMiddleware` contract. The
canonical `configure_application` hook registers it as a middleware alias in
the native Router and appends it to the isolated `web` and `api` groups.
`app.console` uses the native `Console` with
`bootstrap.app.create_application` and retains the framework command catalog.
The pinned framework revision
`9d363041c58e85e422600ccff10d5a0b37e8e291` lets both `ApplicationTest` and
`AsyncApplicationTest` receive this canonical composition hook. Shared test
fixtures must use it so tests exercise the same providers, logging, routes,
middleware, and public asset mount as the running application.

Authentication, Sessions, Mail, and native Views remain framework-dependent;
check the framework documentation and issue #1 before documenting or using
them.

## Engineering standards

- Use strict type annotations, absolute imports, four-space indentation, and
  a maximum of 80 columns for Python source.
- Follow Ruff lint and format rules; keep Pyright in strict mode.
- Preserve explicit sync and async boundaries. Keep blocking work out of async
  handlers.
- Add physically multiline Google-style docstrings for public application
  code and comments only when they explain non-obvious behavior.
- Use Titanspan's Application, Container, Configuration, Console, HTTP,
  Routing, and component APIs. Do not introduce competing infrastructure.
- Use uv exclusively for project dependency management. Update `uv.lock` when
  project dependencies or the framework revision changes.

## Development commands

- `make setup` installs the lock and creates local directories; it creates
  `.env` from `.env.example` only when no `.env` exists.
- `make install` installs the locked project and development dependencies.
- `make dev` starts the local ASGI application.
- `make console ARGS="about"` runs the native Titanspan command catalog.
- `make console ARGS="migrate"` applies native SQLite migrations.
- `make console ARGS="db:seed --force"` runs the application seeder.
- `make test` runs unit and integration tests.
- `make lint`, `make format`, `make typecheck`, and `make syntax` run
  individual checks.
- `make ci` runs the lock, lint, format, syntax, strict type, and test checks.
- For a production-only environment, run `uv sync --locked --no-dev` and
  serve `app.asgi:app` with Uvicorn.

## Tests and configuration

- Add a unit test for isolated behavior and an integration test when changing
  routes, provider registration, configuration, jobs, or lifecycle behavior.
- Keep tests deterministic and local. Do not require paid APIs, external
  databases, brokers, or model providers for the default suite.
- Exercise application services inside `application.context()` when using
  native facades outside an HTTP or job execution scope.
- Keep `.env`, credentials, private data, generated files, and local databases
  out of Git. Debug mode must remain disabled in production.
- Verify all documented commands and configuration against the pinned
  framework source. Never present planned or unfinished framework features as
  available.
