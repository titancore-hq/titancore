# Titancore application

**Engineer beyond limits.**

This repository is the API application skeleton for the
[Titancore framework](https://github.com/titancore-hq/framework).
The framework is installed as a Python library. Application code lives here;
container, HTTP, routing, and component implementations live in the library.

## Setup

Install Python 3.12 or later and uv, then run:

```sh
make setup
make dev
```

Visit `/up` for readiness or `/api/v1/greetings/Ada` for the example API.
HTTP startup does not open a database connection. Set `DATABASE_URL` in `.env`
to use your PostgreSQL database. PostgreSQL with Psycopg 3 is the only supported
database; the framework requires pgvector for its database integration.

The framework dependency is pinned in `pyproject.toml` and `uv.lock` until a
package release is available. This application is named `titancore-app` and
must never be published as the framework's `titancore` distribution.

## Application layout

- `bootstrap/app.py` creates a fresh Application and supplies bootstrapters.
- `bootstrap/providers.py` explicitly lists application and component providers.
- `app/asgi.py` instantiates the separate HTTP kernel and exports `app`.
- `app/providers/` declares application service factories.
- `app/http/controllers/` contains API actions; `app/http/middleware/` contains
  application middleware.
- `app/services/` contains application business logic.
- `app/models/` contains PostgreSQL SQLAlchemy models using the framework base.
- `config/*.yaml` supplies configuration groups. YAML values are literal;
  `bootstrap/app.py` explicitly maps supported environment overrides.
- `routes/api.py` declares routes, nested groups, names, and middleware.
- `routes/console.py` is reserved and is never loaded by HTTP.
- `database/migrations/` contains standard Alembic revisions.
- `storage/app/private/` holds local private files and is never publicly served.
- `tests/unit/<module>/` and `tests/integration/<module>/` separate test scope.

Local disks and Argon2id hashing are explicitly registered. Cache is Redis-only
and is not registered until the application needs it. Queue execution, console
commands, web routes, sessions, and views are not implemented by the pinned
framework; this skeleton supplies no replacement engines.

## Checks

```sh
make ci
uv build
```

The PostgreSQL integration test discovers `titancore_test` on standard local
sockets. Create it with `createdb titancore_test`, or set
`TITANCORE_TEST_DATABASE_URL` for a nonstandard test connection. The test owns a
unique schema, applies and reverses the actual Alembic revision, and leaves
application tables untouched. GitHub CI supplies PostgreSQL with pgvector.

To use a local framework checkout while developing, override its uv source
locally and regenerate the lock. Keep the committed source pinned to a published
Git revision so a clean clone installs without sibling directories.
