# Project Knowledge Base

**Last Updated:** 2024-01-15
**Project:** Python Backend API Template

Authoritative knowledge for Trae AI when working in this repository. Summarizes architecture,
key modules, APIs, data models, configuration, testing, and workflows, with direct code references.

## Maintenance Policy

**CRITICAL:**

- This knowledge is read at the start of every AI run.
- The AI MUST explore the codebase before acting and update the knowledge as it works.
- Keep content generic and adaptable to forks of this template.
- Avoid environment-specific assumptions; prefer repository-relative paths.
- Update knowledge when discovering new patterns, making decisions, or solving problems.

## Related Knowledge Files

For detailed information, see:

- `/.trae/knowledge/architecture.md` - System architecture and design
- `/.trae/knowledge/patterns.md` - Code patterns and conventions
- `/.trae/knowledge/decisions.md` - Architecture decisions and rationale
- `/.trae/knowledge/issues.md` - Known issues and solutions

## Overview

- Framework: FastAPI
- Data: SQLAlchemy (async) + PostgreSQL; test uses SQLite in-memory
- Cache/Tasks: Redis; Celery scaffold present
- Auth/Security: JWT via `python-jose`, password hashing via `passlib[bcrypt]`
- Validation/Settings: Pydantic v2 + `pydantic-settings`
- Tooling: Black, isort, Ruff, MyPy, Pytest (coverage ≥ 70%), Bandit, Safety, Interrogate
- CI/CD: GitLab pipeline with lint/test/build/deploy stages

## Architecture Map

- App entrypoint and lifecycle: `app/main.py:17-36` (lifespan),
  `app/main.py:38-51` (middleware + routers)
- Settings: `app/config/settings.py:8-62` (`Settings` with typed fields, `.env` loaded)
- Logging: `app/core/logging.py:34-43` (Loguru + intercept std logging)
- Database: `app/core/database.py:27-37` (engine), `app/core/database.py:39-47` (sessionmaker),
  `app/core/database.py:50-61` (request session), `app/core/database.py:64-73` (init/close)
- Cache: `app/core/cache.py:12-26` (connect), `app/core/cache.py:33-65` (get/set/delete/exists), `app/core/cache.py:67-72`
- Error handling: `app/middleware/error_handler.py:7-16`
- API routing (v1): `app/api/v1/__init__.py:7-12`
- Schemas: `app/schemas/*` (Pydantic models for request/response)
- Services/Repositories: `app/services/*`, `app/repositories/*`

## API Endpoints

- Root: `GET /` → `app/main.py:54-61`
- Health: `GET /api/v1/health` → `app/api/v1/health.py:11-23`
- Auth:
  - `POST /api/v1/auth/login` → `app/api/v1/auth.py:11-21` (TODO)
  - `POST /api/v1/auth/refresh` → `app/api/v1/auth.py:24-33` (TODO)
- Users:
  - `POST /api/v1/users` → `app/api/v1/users.py:11-21` (TODO)
  - `GET /api/v1/users/{user_id}` → `app/api/v1/users.py:24-34` (TODO)
- Webhooks: Router scaffolded under `app/api/v1/webhooks/` and included via
  `app/api/v1/__init__.py:9-12`

Notes

- Endpoints marked TODO currently raise `HTTP_501_NOT_IMPLEMENTED`.
- Health endpoint touches DB to report status.

## Security

- Password hashing and verification: `app/core/security.py:12,15-22`
- JWT tokens (access/refresh): `app/core/security.py:25-63`
- Token decode/verify: `app/core/security.py:65-75`
- Validators: `app/utils/validators.py:5-17` (password), `app/utils/validators.py:20-26` (username)

## Data Models

- SQLAlchemy base: `app/core/database.py:18-22`
- `User`: `app/models/user.py:10-27` with fields `email`, `username`, `hashed_password`, flags, timestamps

Repositories

- Base repository CRUD: `app/repositories/base.py:12-63`
- User repository: `app/repositories/user_repository.py:11-26`

Services

- User service (business logic): `app/services/user_service.py:12-27` (create),
  `app/services/user_service.py:29-40` (get), `app/services/user_service.py:41-53` (authenticate)

## Configuration and Environment

- Settings model: `app/config/settings.py:8-50`
  - Server `HOST`, `PORT`
  - DB `DATABASE_URL`, pool settings
  - Redis `REDIS_URL`, pool settings
  - Security `SECRET_KEY`, `ALGORITHM`, token expirations
  - CORS: `CORS_ORIGINS`, `CORS_CREDENTIALS`, `CORS_METHODS`, `CORS_HEADERS`
  - API: `API_V1_PREFIX`, `DOCS_URL`, `REDOC_URL`
- `.env` is read automatically (`app/config/settings.py:51-56`)

## Testing and Quality

- Pytest configuration: `pyproject.toml:[tool.pytest.ini_options]`
- Coverage configuration: `pyproject.toml:[tool.coverage.*]`
- Health integration test: `tests/integration/test_health.py:5-11`
- Security unit tests: `tests/unit/test_security.py:12-43`
- Test client fixture and DB override: `tests/conftest.py:45-55`, in-memory SQLite engine: `tests/conftest.py:14-21`
- Pre-commit runs formatting, linting, typing, security, markdown, and coverage ≥ 70% (`.pre-commit-config.yaml`)

Commands

- Format and lint: `black app/ tests/`, `isort app/ tests/`, `ruff check app/ tests/`
- Type check: `mypy app/`
- Tests: `pytest -v`, `pytest --cov=app --cov-report=html`

## Development Flow

- Branches: `main`, `develop`, support `feature/*`, `bugfix/*`, `hotfix/*`, `release/*` (`docs/WORKFLOW.md:3-14`)
- Conventional Commits with `.gitmessage` template (`docs/WORKFLOW.md:80-103`, `docs/CONTRIBUTING.md:130-166`)
- Code review checklist in `docs/WORKFLOW.md:123-142`
- CI stages with PostgreSQL and Redis services for integration tests (`.gitlab-ci.yml`)

## How To Make Changes (Trae AI)

- Follow layering: schema → router → service → repository → model; add unit/integration tests.
- Use `Settings` via `get_settings()`; do not hard-code secrets.
- Respect async patterns for DB and Redis.
- Add docstrings and types; run pre-commit locally.
- Validate performance/security budgets; add simple assertions where relevant.

## Quick References

- App startup/shutdown: `app/main.py:17-36`
- CORS setup: `app/main.py:38-45`
- Router aggregation: `app/api/v1/__init__.py:7-12`
- Error middleware: `app/middleware/error_handler.py:7-16`
- DB session dependency: `app/core/database.py:50-61`
- Cache manager: `app/core/cache.py:12-26,33-65`

---

This knowledge base is maintained alongside `/.trae/rules/project_rules.md` and should be kept current as the code evolves.
