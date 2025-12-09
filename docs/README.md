# Python Backend API

RESTful API backend built with FastAPI, SQLAlchemy, and PostgreSQL.

## Features

- 🚀 FastAPI framework
- 🗄️ PostgreSQL with SQLAlchemy ORM
- 🔐 JWT authentication
- 📦 Redis caching
- ✅ Comprehensive testing
- 🔍 Type hints throughout
- 📝 OpenAPI documentation
- 🐳 Docker support

## Project Structure

```text
.
├── src/
│   ├── api/              # API endpoints
│   │   └── v1/           # API version 1
│   ├── config/           # Configuration
│   ├── core/             # Core functionality (DB, cache, security)
│   ├── models/           # SQLAlchemy models
│   ├── schemas/          # Pydantic schemas
│   ├── services/         # Business logic
│   ├── repositories/     # Data access layer
│   ├── middleware/       # Custom middleware
│   ├── utils/            # Utility functions
│   └── main.py           # Application entry point
├── tests/                # Test suite
│   ├── unit/             # Unit tests
│   └── integration/      # Integration tests
├── docs/                 # Documentation
├── .gitlab/              # GitLab templates
└── .gitlab-ci.yml        # CI/CD pipeline
```

## Quick Start

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis 7+

### Installation

1. Clone repository:

```bash
git clone <repository-url>
cd rest-python-backend-boilerplate
```

1. Create virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

1. Install dependencies:

```bash
pip install -r requirements.txt
```

1. Create `.env` file:

```bash
cp .env.example .env
# Edit .env with your configuration
```

1. Run database migrations:

```bash
alembic upgrade head
```

1. Start server:

```bash
python -m app.main
```

API available at: <http://localhost:8000>
Documentation: <http://localhost:8000/docs>

## Development

### Setup Commit Template

```bash
git config commit.template .gitmessage
```

### Run Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=src --cov-report=html

# Specific test file
pytest tests/unit/test_security.py
```

### Code Quality

```bash
# Format code
black src/ tests/
isort src/ tests/

# Lint code
ruff check src/ tests/

# Type check
mypy src/
```

## Configuration

Environment variables in `.env`:

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection | Required |
| REDIS_URL | Redis connection | Required |
| SECRET_KEY | JWT secret key | Required |
| DEBUG | Debug mode | False |
| LOG_LEVEL | Logging level | INFO |

## API Documentation

Interactive API documentation available at:

- Swagger UI: `/docs`
- ReDoc: `/redoc`

## Testing

### Unit Tests

Located in `tests/unit/`, test individual components in isolation.

### Integration Tests

Located in `tests/integration/`, test component interactions.

### Running Tests

```bash
pytest -v                    # Verbose output
pytest -k test_security     # Run specific tests
pytest --maxfail=1          # Stop on first failure
```

## Deployment

### Docker

```bash
docker build -t api:latest .
docker run -p 8000:8000 api:latest
```

### Docker Compose

```bash
docker-compose up -d
```

## Contributing

See [WORKFLOW.md](../WORKFLOW.md) for development workflow.

1. Create issue
2. Create branch from `develop`
3. Make changes
4. Write tests
5. Submit merge request

## License

MIT License
