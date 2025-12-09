# Pydantic Schema Template

## Basic Schema

```python
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field

class ExampleBase(BaseModel):
    """Base example schema."""

    name: str = Field(..., min_length=1, max_length=255)
    description: str | None = Field(None, max_length=1000)

class ExampleCreate(ExampleBase):
    """Example creation schema."""

    pass

class ExampleUpdate(BaseModel):
    """Example update schema."""

    name: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = Field(None, max_length=1000)

class ExampleResponse(ExampleBase):
    """Example response schema."""

    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True
```

## Advanced Validation

```python
from pydantic import BaseModel, EmailStr, Field, validator

class UserCreate(BaseModel):
    """User creation schema with validation."""

    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50, pattern="^[a-zA-Z0-9_-]+$")
    password: str = Field(..., min_length=8, max_length=100)
    age: int = Field(..., ge=0, le=150)

    @validator("password")
    def validate_password(cls, v: str) -> str:
        """Validate password strength."""
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain uppercase letter")
        if not any(c.islower() for c in v):
            raise ValueError("Password must contain lowercase letter")
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain digit")
        return v

    @validator("username")
    def validate_username(cls, v: str) -> str:
        """Validate username."""
        if v.lower() in ["admin", "root", "system"]:
            raise ValueError("Username not allowed")
        return v
```

## Nested Schema

```python
from pydantic import BaseModel
from datetime import datetime

class AddressSchema(BaseModel):
    """Address schema."""

    street: str
    city: str
    country: str
    postal_code: str

class UserProfile(BaseModel):
    """User profile schema."""

    id: int
    username: str
    email: str
    address: AddressSchema | None = None
    created_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True
```

## Response with Pagination

```python
from typing import Generic, List, TypeVar
from pydantic import BaseModel

T = TypeVar("T")

class PaginatedResponse(BaseModel, Generic[T]):
    """Paginated response schema."""

    items: List[T]
    total: int
    skip: int
    limit: int
    has_next: bool

    @property
    def page(self) -> int:
        """Current page number."""
        return (self.skip // self.limit) + 1

    @property
    def pages(self) -> int:
        """Total number of pages."""
        return (self.total + self.limit - 1) // self.limit
```

