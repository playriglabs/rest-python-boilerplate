# Trae AI Project Rules and Guidelines

This document defines the standards Trae AI must follow when assisting development in this
repository. It encodes code quality, development process, performance, security, and
project-specific conventions, with examples and enforcement via existing automation.

## 1. Code Quality Requirements

### Strict Type Checking and Validation

- Use Python type hints across all public functions and modules.
- Enforce static typing with `mypy` configured in `pyproject.toml`.
- Validate all inbound/outbound data with Pydantic schemas under `app/schemas/`.
- Prefer `Optional[T]` only where genuinely nullable; avoid `Any`.

Example

```python
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.user import UserCreate, UserOut
from app.models.user import User

async def create_user(db: AsyncSession, data: UserCreate) -> UserOut:
    user: Optional[User] = await repo.find_by_email(db, data.email)
    if user is not None:
        raise ValueError("User already exists")
    created = await repo.create(db, data)
    return UserOut.model_validate(created)
```

Enforcement

- `mypy app/` locally and in CI.
- Pydantic model usage required for request/response typing in FastAPI routers.

### Comprehensive Error Handling

- Register and use global error middleware in `app/middleware/error_handler.py:7`.
- Convert internal exceptions to proper HTTP errors; never leak implementation details.
- Log errors with `loguru` at appropriate levels.

Example

```python
from fastapi import HTTPException, status

if not authorized:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
```

Enforcement

- CI runs tests in `tests/` that assert error responses for edge cases.
- Middleware presence and behavior in `app/middleware/error_handler.py:7-16`.

### Consistent Formatting and Style

- Format using `black` and `isort`; lint using `ruff`.
- Follow PEP 8; no commented-out code; meaningful names; small functions.

Commands

```bash
black app/ tests/
isort app/ tests/
ruff check app/ tests/
```

Enforcement

- Pre-commit hooks: Black, isort, Ruff (`.pre-commit-config.yaml`).
- CI lint jobs in `.gitlab-ci.yml` (`lint:format`, `lint:code`).

### Documentation Standards

- Docstrings for all public functions/classes; include Args/Returns/Raises.
- Keep API docs current (`docs/API.md`); update architecture docs on changes.
- Maintain minimum docstring coverage via `interrogate`.

Example

```python
def create_access_token(*args, **kwargs) -> str:
    """Create JWT access token.
    Returns a signed token string. Raises on invalid inputs."""
    ...
```

Enforcement

- Pre-commit `interrogate` with failure threshold (`.pre-commit-config.yaml`).

## 2. Development Processes

### Branch Naming Conventions

- Main: `main`; Integration: `develop`.
- Feature: `feature/<issue-id>-<slug>`
- Bug fix: `bugfix/<issue-id>-<slug>`
- Hotfix: `hotfix/<slug>`
- Release: `release/v<semver>`

Reference

- See `docs/WORKFLOW.md:3-14` and `docs/CONTRIBUTING.md:60-65`.

### Commit Message Guidelines

- Conventional Commits format: `type(scope): subject` with body/footer.
- Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `perf`, `ci`, `build`, `revert`.
- Use `.gitmessage` commit template.

Example

```text
feat(auth): add JWT refresh token functionality

Implement refresh token endpoint and tests.

Closes #123
```

Reference

- `docs/WORKFLOW.md:80-103`, `docs/CONTRIBUTING.md:130-166`.

### Code Review Procedures

- Authors self-review; respond within 24 hours; keep PRs focused.
- Reviewers check code quality, tests, documentation, security, performance.
- Squash when appropriate; require green CI before merge.

Reference

- `docs/WORKFLOW.md:57-78,123-142,220-232`.

### Testing Requirements

- Unit tests for business logic (`tests/unit/`).
- Integration tests for API/database (`tests/integration/`).
- E2E-style API tests using FastAPI test client or `httpx`.
- Coverage minimum: 70%.

Commands

```bash
pytest -v
pytest --cov=app --cov-report=term --cov-report=html
```

Enforcement

- Pre-commit local `pytest-coverage` hook (70% min).
- CI test matrix with coverage enforcement in `.gitlab-ci.yml`.

## 3. Performance Standards

### Budgets

- API endpoints: p95 latency ≤ 200 ms in CI integration tests.
- DB queries: p95 execution ≤ 100 ms for common paths.
- Memory: API process steady-state RSS ≤ 256 MB; Celery workers ≤ 512 MB.
- Background tasks: average execution ≤ 500 ms for standard jobs.

Guidelines

- Use async DB operations and connection pooling (`app/core/database.py`).
- Cache hot paths via Redis (`app/core/cache.py`).
- Avoid N+1 queries; prefer joins and set-based operations.
- Validate schema sizes; avoid oversized payloads.

Example: Execution Time Assertion

```python
import time

start = time.perf_counter()
response = await client.get("/api/v1/health")
elapsed_ms = (time.perf_counter() - start) * 1000
assert elapsed_ms <= 200
```

Example: Memory Check with `tracemalloc`

```python
import tracemalloc
tracemalloc.start()
# run function
current, peak = tracemalloc.get_traced_memory()
assert peak < 256 * 1024 * 1024  # 256 MB
```

Enforcement

- Document and assert budgets in tests; include simple time/memory assertions.
- Optional: extend CI to parse performance test results when available.

## 4. Security Requirements

### Input Validation Rules

- Use Pydantic schemas for all request bodies and responses (`app/schemas/`).
- Validate IDs, emails, and enums via constrained types and validators.

Example

```python
from pydantic import BaseModel, EmailStr

class LoginRequest(BaseModel):
    email: EmailStr
    password: str
```

### Authentication Standards

- Implement JWT access/refresh per `app/core/security.py:25-63`.
- Use strong `SECRET_KEY`; rotate keys when needed; set reasonable expirations.
- Protect endpoints via dependency injection that validates tokens.

### Data Protection Measures

- Hash passwords with bcrypt (`app/core/security.py:12,20-22`).
- Secrets in environment variables (no hard-coded secrets) per `app/config/settings.py:51-56`.
- Configure CORS appropriately (`app/config/settings.py:36-40`); lock down in production.
- Use TLS in production; disable debug mode (`DEBUG=False`).

Enforcement

- Pre-commit Bandit and Safety checks.
- CI security jobs (`lint:security`) produce reports.

## 5. Project-Specific Conventions

### Directory Structure

- Application code under `app/` (routers, models, schemas, services, repositories).
- Tests under `tests/` with `unit/` and `integration/`.
- Config in `app/config/` with Pydantic `Settings` (`app/config/settings.py:8-62`).

### Naming Patterns

- Modules and functions: `snake_case`.
- Classes: `PascalCase`.
- Constants/envs: `UPPER_CASE`.
- Private helpers: prefix with `_` when appropriate.

### Configuration Management

- Centralize via `Settings` class and `get_settings()` LRU cache.
- `.env` file for local development; never commit secrets.
- Use typed settings fields; avoid `str` for numeric limits.

Example

```python
from app.config.settings import get_settings
settings = get_settings()
assert settings.DATABASE_URL
```

## Automation and Enforcement Map

- Pre-commit (`.pre-commit-config.yaml`)
  - Formatting: Black, isort
  - Linting: Ruff
  - Types: MyPy
  - Security: Bandit, Safety, private key detection
  - Docs: Interrogate, Markdownlint
  - Tests: Pytest coverage ≥ 70%

- CI/CD (`.gitlab-ci.yml`)
  - Lint stage: format, lint, types, security
  - Test stage: unit/integration with services (PostgreSQL, Redis)
  - Build/Deploy stages per branch rules
  - Coverage threshold configurable via `inputs.coverage_threshold`

- Local Commands
  - `black app/ tests/`
  - `isort app/ tests/`
  - `ruff check app/ tests/`
  - `mypy app/`
  - `pytest --cov=app --cov-report=html`

## Trae AI Operating Principles

### Core Principles

- **Prefer editing existing files**; avoid adding new dependencies unless required.
- **Mimic repository style** and tooling; use `black`, `isort`, `ruff`, `mypy`.
- **Validate changes** by running lint and tests locally where feasible.
- **Do not commit secrets**; use environment variables; respect `Settings` model.
- **For new endpoints**: add router, schema, service, repository, and tests.
- **Keep performance/security budgets** in mind; add assertions in tests when relevant.

### Template Adaptability

**This is a TEMPLATE/BOILERPLATE project:**

- Code should be generic and reusable
- Patterns should be adaptable
- Documentation should guide users
- Examples should be clear
- Structure should be maintainable

**When adding features:**

- Make them configurable
- Provide clear examples
- Document in knowledge base
- Consider template users' needs
- Maintain flexibility

### Knowledge and Context Policy

#### CRITICAL: Mandatory Exploration and Knowledge Management

- **ALWAYS** read project knowledge from `/.trae/knowledge/` at the start of every run.
- **ALWAYS** explore the codebase before making any changes or answering questions.
- **ALWAYS** update knowledge base when discovering new patterns, making decisions, or solving problems.
- Keep knowledge generic and adaptable to forks; use repository-relative paths.

**Exploration Requirements (MANDATORY):**

Before ANY action, you MUST:

1. **Search the codebase** for related code:
   - Use semantic search: "How does X work?"
   - Use pattern search: `grep("pattern", path="app/")`
   - Find similar implementations

2. **Read knowledge base files:**
   - `/.trae/knowledge/project_knowledge.md` - Main knowledge base
   - `/.trae/knowledge/architecture.md` - System architecture (if exists)
   - `/.trae/knowledge/patterns.md` - Code patterns (if exists)
   - `/.trae/knowledge/decisions.md` - Architecture decisions (if exists)
   - `/.trae/knowledge/issues.md` - Known issues (if exists)

3. **Check existing patterns:**
   - Look for similar implementations
   - Understand current conventions
   - Review related files

4. **Understand context:**
   - Why code exists
   - How it's used
   - Dependencies
   - Impact of changes

**Knowledge Base Update Requirements:**

Update knowledge base when:

- Making architectural decisions
- Creating new patterns
- Solving complex problems
- Discovering issues
- Making important changes
- Learning new information

**Template Adaptability:**

- This is a TEMPLATE/BOILERPLATE project
- Keep knowledge generic and adaptable
- Document customization points
- Provide clear examples
- Maintain flexibility

**NEVER skip exploration. Always understand before acting.**

## Examples Referenced

- Error handler middleware: `app/middleware/error_handler.py:7-16`
- Security utilities: `app/core/security.py:12,20-22,25-63`
- Settings management: `app/config/settings.py:8-62`
- Auth router scaffold: `app/api/v1/auth.py:11-21,24-33`

## CI/CD Extensibility (Optional)

- Performance testing can be integrated by adding lightweight assertions in integration tests.
- If adopting `pytest-benchmark` or `locust`, add jobs under `test` stage to publish performance artifacts.
- Memory profiling can use `tracemalloc` without extra dependencies.

---

This file is the authoritative source for Trae AI behavior in this project.
Deviations must be justified and documented via code review.
