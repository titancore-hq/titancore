.DEFAULT_GOAL := help

.PHONY: help install setup dev test test-unit test-integration lint format \
	format-check syntax typecheck lock-check check build docker-check ci clean

UV_RUN := uv run --locked

help: ## Show development commands
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z_-]+:.*## / {printf "%-18s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Install locked application and development dependencies
	uv sync --locked

setup: install ## Install dependencies and safely prepare local files
	@mkdir -p storage/logs
	@if test -e .env; then \
		printf '%s\n' '.env exists; leaving it unchanged'; \
	else \
		cp .env.example .env; \
	fi

dev: ## Start the local FastAPI application with reload enabled
	$(UV_RUN) uvicorn app.asgi:app --reload

test: ## Run all unit and integration tests
	$(UV_RUN) pytest -q

test-unit: ## Run isolated application behavior tests
	$(UV_RUN) pytest tests/unit -m unit -q

test-integration: ## Run real application and HTTP integration tests
	$(UV_RUN) pytest tests/integration -m integration -q

lint: ## Check Python source with Ruff
	$(UV_RUN) ruff check .

format: ## Format Python source with Ruff
	$(UV_RUN) ruff format .

format-check: ## Verify Ruff formatting without changes
	$(UV_RUN) ruff format --check .

syntax: ## Parse maintained Python source and tests
	$(UV_RUN) python -m compileall -q app bootstrap config routes tests

typecheck: ## Run strict Pyright checks
	$(UV_RUN) pyright

lock-check: ## Verify project metadata matches uv.lock
	uv lock --check

check: lock-check lint format-check syntax typecheck test ## Run all local quality checks

build: ## Build the application wheel and source archive
	uv build

docker-check: ## Verify the container with its real HTTP health check
	@set -eu; \
	project="titanspan-app-check-$$$$"; \
	image="titanspan-app:check-$$$$"; \
	cleanup() { \
		status=$$?; \
		docker compose --project-name "$$project" down --rmi local \
			--remove-orphans >/dev/null 2>&1 || true; \
		docker image rm "$$image" >/dev/null 2>&1 || true; \
		trap - EXIT; \
		exit "$$status"; \
	}; \
	trap cleanup EXIT; \
	export TITANSPAN_APP_IMAGE="$$image"; \
	docker compose --project-name "$$project" config --quiet; \
	docker compose --project-name "$$project" build; \
	docker compose --project-name "$$project" up --detach --wait \
		--wait-timeout 60

ci: check build docker-check ## Run canonical application CI checks

clean: ## Remove local test, build, and Python cache artifacts
	rm -rf .pytest_cache .ruff_cache .pyright .coverage htmlcov \
		build dist
