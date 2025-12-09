# Architecture Knowledge Base

**Last Updated:** 2024-01-15
**Project:** Python Backend API Template

## System Architecture

### Overview

This is a FastAPI-based REST API template with:

- Layered architecture (API → Service → Repository → Model)
- Async/await throughout
- PostgreSQL database
- Redis caching
- Celery background tasks
- JWT authentication

### Directory Structure

```text
app/
├── api/              # API layer - HTTP endpoints
│   └── v1/          # API versioning
│       ├── routes/  # Route handlers
│       └── webhooks/ # Webhook handlers
├── config/          # Configuration
├── core/            # Core functionality (DB, cache, security)
├── models/          # SQLAlchemy models
├── schemas/         # Pydantic schemas
├── services/        # Business logic layer
├── repositories/    # Data access layer
├── tasks/           # Celery background tasks
├── middleware/      # Custom middleware
├── utils/           # Utility functions
├── cli.py           # CLI commands
└── main.py          # Application entry point
```

### Layer Responsibilities

#### API Layer (`app/api/`)

- **Purpose:** HTTP request/response handling
- **Responsibilities:**
  - Route definitions
  - Request validation
  - Response formatting
  - Error handling
- **Dependencies:** Services, Schemas

#### Service Layer (`app/services/`)

- **Purpose:** Business logic
- **Responsibilities:**
  - Business rules
  - Orchestration
  - Transaction management
- **Dependencies:** Repositories, Models

#### Repository Layer (`app/repositories/`)

- **Purpose:** Data access abstraction
- **Responsibilities:**
  - Database queries
  - CRUD operations
  - Query optimization
- **Dependencies:** Models, Database

#### Model Layer (`app/models/`)

- **Purpose:** Data representation
- **Responsibilities:**
  - Database schema
  - Relationships
  - Data validation
- **Dependencies:** Database

### Core Components

#### Database (`app/core/database.py`)

- **Pattern:** Lazy initialization
- **Connection:** Async SQLAlchemy
- **Session Management:** Dependency injection
- **Note:** Engine created on first use, not import

#### Cache (`app/core/cache.py`)

- **Pattern:** Singleton manager
- **Backend:** Redis
- **Usage:** Session storage, API caching

#### Security (`app/core/security.py`)

- **Authentication:** JWT tokens
- **Password:** Bcrypt hashing
- **Tokens:** Access + Refresh tokens

### Background Tasks

#### Celery (`app/tasks/`)

- **Broker:** Redis
- **Pattern:** Task classes with callbacks
- **Usage:** Async processing, periodic tasks

### Configuration

#### Settings (`app/config/settings.py`)

- **Source:** Environment variables
- **Validation:** Pydantic Settings
- **Caching:** LRU cache for performance

#### JSON Configs (`app/config/*.json`)

- **Purpose:** Complex configuration data
- **Examples:** Chains, contracts, buffers
- **Loading:** Utility functions in `app/utils/config_loader.py`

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

- Global error handler middleware
- HTTPException for API errors
- Structured logging
- Error context preservation

### Security

- JWT authentication
- Password hashing (bcrypt)
- CORS configuration
- Environment variable secrets

### Testing

- Unit tests: `tests/unit/`
- Integration tests: `tests/integration/`
- Coverage: Minimum 70%
- Fixtures: `tests/conftest.py`

---

## Evolution Notes

### 2024-01-15: Initial Template

- Created layered architecture
- Implemented async patterns
- Added Celery for background tasks
- Added CLI with Typer
- Added webhook structure

### Future Considerations

- Add GraphQL support (optional)
- Add WebSocket support (optional)
- Add rate limiting
- Add API versioning strategy
- Add monitoring/observability
