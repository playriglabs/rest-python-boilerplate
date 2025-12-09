# Architecture

## Overview

This is a layered architecture following best practices for maintainability and scalability.

## Layers

### 1. API Layer (`app/api/`)

- **Responsibility**: HTTP request/response handling
- **Components**: Route handlers, request validation
- **Dependencies**: Schemas, Services

### 2. Service Layer (`app/services/`)

- **Responsibility**: Business logic
- **Components**: Business rules, orchestration
- **Dependencies**: Repositories, Models

### 3. Repository Layer (`app/repositories/`)

- **Responsibility**: Data access
- **Components**: Database queries, CRUD operations
- **Dependencies**: Models, Database

### 4. Model Layer (`app/models/`)

- **Responsibility**: Data representation
- **Components**: SQLAlchemy models
- **Dependencies**: Database

## Core Components

### Configuration (`app/config/`)

- Settings management
- Environment variables
- Configuration validation

### Core (`app/core/`)

- Database connection
- Cache management
- Security utilities
- Logging setup

### Schemas (`app/schemas/`)

- Pydantic models
- Request/response validation
- Data serialization

### Middleware (`app/middleware/`)

- Error handling
- Request logging
- Custom processing

### Utils (`app/utils/`)

- Helper functions
- Validators
- Common utilities

## Data Flow

```text
Request → API Layer → Service Layer → Repository Layer → Database
                ↓
              Response
```

1. **Request arrives** at API endpoint
2. **Validation** using Pydantic schemas
3. **Business logic** executed in service layer
4. **Data access** through repository layer
5. **Response** serialized and returned

## Design Patterns

### Dependency Injection

FastAPI's dependency system for loose coupling.

```python
def get_db() -> AsyncSession:
    ...

@router.get("/users")
async def get_users(db: AsyncSession = Depends(get_db)):
    ...
```

### Repository Pattern

Abstraction over data access.

```python
class UserRepository(BaseRepository[User]):
    async def get_by_email(self, db, email):
        ...
```

### Service Pattern

Business logic separation.

```python
class UserService:
    @staticmethod
    async def create_user(db, user_data):
        ...
```

## Security

### Authentication

- JWT tokens for stateless authentication
- Access tokens (short-lived)
- Refresh tokens (long-lived)

### Password Hashing

- Bcrypt for password hashing
- Never store plain passwords

### CORS

- Configurable CORS middleware
- Whitelist trusted origins

## Caching

### Redis

- Session storage
- API response caching
- Rate limiting

### Strategy

```python
async def get_user(user_id: int):
    # Check cache
    cached = await cache.get(f"user:{user_id}")
    if cached:
        return cached

    # Get from database
    user = await db.get(user_id)

    # Store in cache
    await cache.set(f"user:{user_id}", user, expire=300)
    return user
```

## Database

### Async SQLAlchemy

- Non-blocking database operations
- Connection pooling
- Transaction management

### Migrations

- Alembic for schema migrations
- Version controlled changes
- Rollback support

## Testing

### Unit Tests

- Test individual components
- Mock dependencies
- Fast execution

### Integration Tests

- Test component interactions
- Real database (test instance)
- API endpoint testing

## Logging

### Structured Logging

- JSON format for production
- Loguru for flexible logging
- Context propagation

### Log Levels

- DEBUG: Development details
- INFO: General information
- WARNING: Warning messages
- ERROR: Error conditions
- CRITICAL: Critical failures

## Error Handling

### Global Error Handler

- Catch unhandled exceptions
- Return consistent error format
- Log errors for debugging

### Custom Exceptions

- Domain-specific exceptions
- HTTP status mapping
- User-friendly messages

## Performance

### Async/Await

- Non-blocking I/O operations
- Concurrent request handling
- Better resource utilization

### Connection Pooling

- Database connection reuse
- Redis connection pool
- Reduced connection overhead

### Caching Strategy

- Cache frequently accessed data
- Cache invalidation on updates
- TTL-based expiration

## Scalability

### Horizontal Scaling

- Stateless application design
- Load balancer compatible
- Session stored in Redis

### Database Scaling

- Read replicas
- Connection pooling
- Query optimization

## Monitoring

### Health Checks

- `/health` endpoint
- Database connectivity
- Redis connectivity

### Metrics (TODO)

- Request count
- Response time
- Error rate
- Database queries

## Best Practices

1. **Separation of Concerns**: Each layer has single responsibility
2. **Dependency Injection**: Loose coupling between components
3. **Type Hints**: Full type coverage for better IDE support
4. **Async/Await**: Non-blocking operations throughout
5. **Testing**: Comprehensive test coverage
6. **Documentation**: Code and API documentation
7. **Security**: JWT auth, password hashing, CORS
8. **Error Handling**: Graceful error management
