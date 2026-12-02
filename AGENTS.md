# Application guidance

This is the official Titancore API application skeleton. Keep the conventional
application structure and use the framework as an installed Python library.
The canonical library repository is <https://github.com/titancore-hq/framework>.

## Ownership

- `bootstrap/app.py` is the composition root. Application accepts only
  `base_path`; bootstrap sequences and providers are supplied explicitly.
- `bootstrap/providers.py` creates fresh provider instances per application.
  Provider modules are `service_provider.py` in the library; app-owned bindings
  currently live in `app/providers/service_provider.py`.
- `app/asgi.py` instantiates the separate HTTP kernel. Never place it inside
  Application or duplicate the framework lifecycle.
- `routes/api.py` declares API routes through the real Router API. Use callback
  groups with `prefix`, `name`, `middleware`, and `group`.
- `routes/console.py` remains reserved for a future console kernel. Do not
  fabricate console, queue, testing, session, or view APIs.
- Configuration is literal YAML. Map environment values explicitly through
  the application's loaded Env repository in the composition root.
- Database support is PostgreSQL only, using SQLAlchemy, Psycopg 3, pgvector,
  and Alembic. Never introduce SQLite or an app-owned ORM or migration engine.
- Cache is Redis-only. Local filesystem disks and S3-compatible disks use the
  framework filesystem provider; password hashing uses its hashing provider.
- Add AI, auth, workflow, cache, or other providers explicitly when used. Keep
  application prompts, account retrieval, policies, and business models here.
- Use public framework APIs from the exact revision in `uv.lock`. Never copy
  framework internals or publish this project as the `titancore` distribution.

## Engineering

Keep one cohesive class per file, protocols in framework contracts, clear
spacing, absolute imports, complete annotations, and physically multiline
Google-style docstrings. Follow DRY, KISS, SOLID and the existing naming style.
Preserve the license, attribution, user changes, and Git history.

Use uv for dependencies and GNU Make for checks. Run `make ci` and `uv build`.
Place tests in `tests/unit/<module>` and `tests/integration/<module>`. Tests use
real ASGI and PostgreSQL boundaries with no intentional skips. PostgreSQL tests
discover `titancore_test` locally or honor `TITANCORE_TEST_DATABASE_URL`.

Keep credentials and runtime artifacts out of Git. Setup preserves an existing
`.env`. Private storage is never mounted publicly. Commit, push, publish, or
change hosted settings only when the current user request authorizes it.
