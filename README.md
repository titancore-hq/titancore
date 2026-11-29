![Titanspan mark](public/assets/titanspan-mark.png)

# Titanspan

**Engineer beyond limits.**

[![CI](https://github.com/titanspan/titanspan/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/titanspan/titanspan/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

This repository is the official, maintained application skeleton for
[Titanspan](https://github.com/titanspan/framework), an async-first Python
framework for agentic applications, stateful workflows, orchestration, and
concurrent data processing.

The framework is under active development. This skeleton uses its retained
application foundation, settings integration, and Dishka dependency
injection. FastAPI and Starlette handle HTTP routing and responses. Database,
queue, authentication, and other feature integrations are not included.

The skeleton is a working application, not a collection of placeholders. Its
welcome page and health endpoint run through the canonical bootstrap and use
application-owned settings and a registered provider.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- GNU Make for the documented development commands
- Docker Compose for container verification

## Install and run

~~~sh
git clone https://github.com/titanspan/titanspan.git
cd titanspan
make setup
make dev
~~~

The application listens on <http://127.0.0.1:8000>.

- GET / serves the branded welcome page.
- GET /health returns application identity and health status.
- /assets/ serves the public logo and stylesheet.

make setup installs the locked dependencies, creates the local log directory,
and copies .env.example only when .env does not exist. The framework is
installed from the exact Git revision recorded in uv.lock; a separate
framework checkout is not required.

## Application structure

~~~text
app/
  providers/       Application-owned Dishka provider
  services/        Application business logic example
bootstrap/
  app.py           Canonical framework and FastAPI composition
config/
  settings.py      Environment-backed application settings
public/assets/     Public logo and stylesheet
routes/
  web.py           Welcome and health endpoints
storage/logs/      Local runtime logs
tests/
  integration/     Real bootstrap, dependency, and HTTP behavior
  unit/            Isolated application behavior
~~~

bootstrap/app.py creates a titanspan.Application, registers the application
provider and settings, and adds FastAPI routes. Dishka owns dependency
construction and lifetime. The application depends on the normal titanspan
package dependency rather than assembling framework internals.

## Configuration

.env.example contains the small set of application settings:

- APP_NAME controls the displayed application name.
- APP_ENV identifies the environment.
- APP_DEBUG controls the application debug setting.

Pydantic Settings reads these values from the process environment and the
application .env file. Keep credentials and real environment files out of
Git.

## Development

~~~sh
make setup
make check
make ci
~~~

make check runs lock verification, Ruff, syntax compilation, strict Pyright,
and unit and integration tests. make ci also builds the application
distribution and verifies a non-root Docker container with a real HTTP
health request. GitHub Actions checks Python 3.12 through 3.15.

Use make dev to run the application and make test to run its tests.
uv sync --locked is the direct environment installation command.

## Development direction

Titanspan develops incrementally around concrete application requirements.
Prefer established dependencies, keep the skeleton usable, and demonstrate
new framework APIs here when they solve a real application need. Planned work
is tracked in the [framework roadmap](https://github.com/titanspan/framework/blob/main/ROADMAP.md).

## Contributing

Keep changes focused on the skeleton's application structure, examples, and
developer experience. Run make ci before proposing changes. Use this
repository's issues for skeleton-specific concerns and the
[framework repository](https://github.com/titanspan/framework) for framework
defects or API proposals. See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md).
