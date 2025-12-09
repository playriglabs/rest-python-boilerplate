# Code Patterns Knowledge Base

**Last Updated:** 2024-01-15  
**Project:** Python Backend API Template

## Common Patterns

### 1. API Route Pattern

**Location:** `app/api/v1/routes/`

**Pattern:**
```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.example import ExampleCreate, ExampleResponse
from app.services.example_service import ExampleService

router = APIRouter()

@router.post("", response_model=ExampleResponse, status_code=status.HTTP_201_CREATED)
async def create_example(
    data: ExampleCreate,
    db: AsyncSession = Depends(get_db),
) -> ExampleResponse:
    """Create new example."""
    return await ExampleService.create(db, data)
```

**Key Points:**
- Use dependency injection for database session
- Return Pydantic schemas
- Use appropriate HTTP status codes
- Keep routes thin, delegate to services

### 2. Service Layer Pattern

**Location:** `app/services/`

**Pattern:**
```python
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.example import Example
from app.repositories.example_repository import ExampleRepository
from app.schemas.example import ExampleCreate

class ExampleService:
    @staticmethod
    async def create(db: AsyncSession, data: ExampleCreate) -> Example:
        """Create new example."""
        repository = ExampleRepository()
        return await repository.create(db, data.dict())
```

**Key Points:**
- Static methods for stateless operations
- Business logic here, not in API layer
- Use repositories for data access
- Return models, not schemas

### 3. Repository Pattern

**Location:** `app/repositories/`

**Pattern:**
```python
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.example import Example
from app.repositories.base import BaseRepository

class ExampleRepository(BaseRepository[Example]):
    def __init__(self):
        super().__init__(Example)
    
    async def get_by_name(self, db: AsyncSession, name: str) -> Optional[Example]:
        """Get example by name."""
        result = await db.execute(select(Example).where(Example.name == name))
        return result.scalar_one_or_none()
```

**Key Points:**
- Extend BaseRepository for common CRUD
- Add custom query methods
- Use SQLAlchemy 2.0 style
- Return models or None

### 4. Model Pattern

**Location:** `app/models/`

**Pattern:**
```python
from datetime import datetime
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base

class Example(Base):
    """Example model."""
    
    __tablename__ = "examples"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<Example(id={self.id}, name={self.name})>"
```

**Key Points:**
- Use SQLAlchemy 2.0 Mapped[] syntax
- Always include __repr__
- Use appropriate column types
- Add indexes for frequently queried fields

### 5. Schema Pattern

**Location:** `app/schemas/`

**Pattern:**
```python
from datetime import datetime
from pydantic import BaseModel, Field

class ExampleBase(BaseModel):
    """Base example schema."""
    name: str = Field(..., min_length=1, max_length=255)

class ExampleCreate(ExampleBase):
    """Example creation schema."""
    pass

class ExampleUpdate(BaseModel):
    """Example update schema."""
    name: str | None = Field(None, min_length=1, max_length=255)

class ExampleResponse(ExampleBase):
    """Example response schema."""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
```

**Key Points:**
- Base schema for common fields
- Create schema for POST requests
- Update schema for PUT/PATCH (all fields optional)
- Response schema includes all fields
- Use Field() for validation

### 6. Background Task Pattern

**Location:** `app/tasks/`

**Pattern:**
```python
from celery import Task
from loguru import logger

from app.tasks.celery_app import celery_app

class CallbackTask(Task):
    """Base task with callbacks."""
    
    def on_success(self, retval, task_id, args, kwargs):
        logger.info(f"Task {task_id} succeeded")
    
    def on_failure(self, exc, task_id, args, kwargs, einfo):
        logger.error(f"Task {task_id} failed: {exc}")

@celery_app.task(base=CallbackTask, bind=True, max_retries=3)
def example_task(self, data: dict):
    """Example background task."""
    try:
        # Task logic
        return {"status": "success"}
    except Exception as exc:
        raise self.retry(exc=exc, countdown=2 ** self.request.retries)
```

**Key Points:**
- Use CallbackTask for logging
- Implement retry logic
- Use exponential backoff
- Log all operations

### 7. Webhook Handler Pattern

**Location:** `app/api/v1/webhooks/`

**Pattern:**
```python
from fastapi import APIRouter, Header, HTTPException, Request, status
from loguru import logger

router = APIRouter()

@router.post("")
async def handle_webhook(
    request: Request,
    x_signature: str = Header(None, alias="X-Webhook-Signature"),
):
    """Handle webhook."""
    body = await request.body()
    
    # Verify signature
    if not verify_signature(body, x_signature):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid signature")
    
    # Process webhook
    payload = await request.json()
    logger.info(f"Webhook received: {payload}")
    
    # Queue background task if needed
    # from app.tasks.example_tasks import process_webhook
    # process_webhook.delay(payload)
    
    return {"status": "received"}
```

**Key Points:**
- Always verify signatures
- Log all webhooks
- Use background tasks for processing
- Return quickly (don't block)

### 8. Configuration Loading Pattern

**Location:** `app/utils/config_loader.py`

**Pattern:**
```python
from pathlib import Path
import json
from typing import Dict, Any

def load_json_config(filename: str) -> Dict[str, Any]:
    """Load JSON configuration file."""
    config_path = Path(__file__).parent.parent / "config" / filename
    
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {filename}")
    
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)
```

**Key Points:**
- Use pathlib for paths
- Handle missing files
- Return typed dictionaries
- Cache if frequently accessed

### 9. Dependency Injection Pattern

**Location:** `app/api/dependencies.py`

**Pattern:**
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import decode_token

security = HTTPBearer()

async def get_current_user(
    credentials = Depends(security),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Get current authenticated user."""
    token = credentials.credentials
    payload = decode_token(token)
    
    if not payload:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token")
    
    return {"id": payload.get("sub")}
```

**Key Points:**
- Use FastAPI Depends
- Chain dependencies
- Return typed values
- Handle errors appropriately

### 10. Error Handling Pattern

**Location:** `app/middleware/error_handler.py`

**Pattern:**
```python
from fastapi import Request
from fastapi.responses import JSONResponse
from loguru import logger

async def error_handler_middleware(request: Request, call_next):
    """Global error handler."""
    try:
        return await call_next(request)
    except Exception as exc:
        logger.exception(f"Unhandled exception: {exc}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )
```

**Key Points:**
- Catch all exceptions
- Log with context
- Return consistent format
- Don't expose internal details

---

## Pattern Evolution

### When to Create New Patterns
- New requirement doesn't fit existing patterns
- Multiple similar implementations emerge
- Team consensus on new approach

### When to Update Patterns
- Pattern becomes outdated
- Better approach discovered
- Requirements change
- Performance improvements found

### Pattern Documentation
- Always document in this file
- Include examples
- Explain rationale
- Reference related patterns

