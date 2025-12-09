# Architecture Knowledge Base

**Last Updated:** 2024-01-15
**Project:** Python Backend API Template

## System Architecture

### Overview

FastAPI-based REST API template with layered architecture:

- **API Layer** → **Service Layer** → **Repository Layer** → **Model Layer**
- Async/await throughout
- PostgreSQL database (async SQLAlchemy)
- Redis caching and Celery broker
- JWT authentication
- Background task processing (Celery)

### Directory Structure

```text
app/
├── api/              # API layer - HTTP endpoints
│   └── v1/          # API versioning
│       ├── routes/  # Route handlers (auth, users, health)
│       └── webhooks/ # Webhook handlers
├── config/          # Configuration (settings + JSON files)
├── core/            # Core functionality
│   ├── database.py  # Database connection (lazy initialization)
│   ├── cache.py     # Redis cache manager
│   ├── security.py  # JWT, password hashing
│   └── logging.py   # Structured logging
├── models/          # SQLAlchemy models
├── schemas/         # Pydantic schemas
├── services/        # Business logic layer
├── repositories/    # Data access layer
├── tasks/           # Celery background tasks
├── middleware/      # Custom middleware
├── utils/           # Utility functions
├── cli.py           # CLI commands (Typer)
└── main.py          # Application entry point
```

### Layer Responsibilities

**API Layer (`app/api/`):**

- HTTP request/response handling
- Route definitions
- Request validation
- Response formatting
- Dependencies: Services, Schemas

**Service Layer (`app/services/`):**

- Business logic
- Orchestration
- Transaction management
- Dependencies: Repositories, Models

**Repository Layer (`app/repositories/`):**

- Data access abstraction
- Database queries
- CRUD operations
- Dependencies: Models, Database

**Model Layer (`app/models/`):**

- Data representation
- Database schema
- Relationships
- Dependencies: Database

### Core Components

**Database (`app/core/database.py`):**

- Pattern: Lazy initialization (prevents connection on import)
- Connection: Async SQLAlchemy with asyncpg
- Session: Dependency injection via `get_db()`
- Engine: Created on first use, not import

**Cache (`app/core/cache.py`):**

- Pattern: Singleton manager
- Backend: Redis
- Usage: Session storage, API caching

**Security (`app/core/security.py`):**

- Authentication: JWT tokens (access + refresh)
- Password: Bcrypt hashing
- Token validation: Decode and verify

**Background Tasks (`app/tasks/`):**

- Framework: Celery
- Broker: Redis
- Pattern: Task classes with callbacks
- Usage: Async processing, periodic tasks

### Configuration

**Settings (`app/config/settings.py`):**

- Source: Environment variables
- Validation: Pydantic Settings
- Caching: LRU cache for performance
- Pattern: `get_settings()` singleton

**JSON Configs (`app/config/*.json`):**

- Purpose: Complex configuration data
- Examples: chains.json, contracts.json, buffers.json
- Loading: Utility functions in `app/utils/config_loader.py`

### Data Flow

```text
Request → API Layer → Service Layer → Repository Layer → Database
                ↓
            Response
```

### Async Pattern

- All I/O operations are async
- Database operations use AsyncSession
- External API calls are async
- Background tasks use Celery

### Error Handling

- Global error handler middleware (`app/middleware/error_handler.py`)
- HTTPException for API errors
- Structured logging with loguru
- Error context preservation

### Security

- JWT authentication (access + refresh tokens)
- Password hashing (bcrypt)
- CORS configuration
- Environment variable secrets
- Input validation (Pydantic)

### Testing

- Unit tests: `tests/unit/`
- Integration tests: `tests/integration/`
- Coverage: Minimum 70%
- Fixtures: `tests/conftest.py`
- Test database: In-memory SQLite

---

## Key Files Reference

- **App entrypoint:** `app/main.py:17-36` (lifespan), `app/main.py:38-51` (middleware + routers)
- **Settings:** `app/config/settings.py:8-62`
- **Database:** `app/core/database.py:27-37` (engine), `app/core/database.py:50-61` (session)
- **Cache:** `app/core/cache.py:12-26` (connect), `app/core/cache.py:33-65` (operations)
- **Security:** `app/core/security.py:12,15-22` (password), `app/core/security.py:25-63` (JWT)
- **Error handler:** `app/middleware/error_handler.py:7-16`
- **API routing:** `app/api/v1/__init__.py:7-12`

---

## Evolution Notes

### 2024-01-15: Initial Template

- Created layered architecture
- Implemented async patterns
- Added Celery for background tasks
- Added CLI with Typer
- Added webhook structure
- Lazy database initialization

### Future Considerations

- GraphQL support (optional)
- WebSocket support (optional)
- Rate limiting
- API versioning strategy
- Monitoring/observability
