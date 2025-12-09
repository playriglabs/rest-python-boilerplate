# Test Examples

## Unit Test

```python
import pytest
from app.core.security import get_password_hash, verify_password

def test_password_hashing():
    """Test password hashing."""
    password = "testpassword123"
    hashed = get_password_hash(password)
    assert hashed != password
    assert verify_password(password, hashed)

def test_password_verification_fails():
    """Test password verification fails with wrong password."""
    password = "testpassword123"
    wrong_password = "wrongpassword"
    hashed = get_password_hash(password)
    assert not verify_password(wrong_password, hashed)
```

## Integration Test

```python
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.core.security import get_password_hash

@pytest.mark.asyncio
async def test_create_user(client: TestClient, db_session: AsyncSession):
    """Test user creation endpoint."""
    response = client.post(
        "/api/v1/users",
        json={
            "email": "test@example.com",
            "username": "testuser",
            "password": "TestPass123!",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["username"] == "testuser"
    assert "id" in data

@pytest.mark.asyncio
async def test_get_user(client: TestClient, db_session: AsyncSession):
    """Test get user endpoint."""
    # Create user
    user = User(
        email="test@example.com",
        username="testuser",
        hashed_password=get_password_hash("password"),
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)

    # Get user
    response = client.get(f"/api/v1/users/{user.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user.id
    assert data["email"] == user.email
```

## Fixture Example

```python
import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.core.security import get_password_hash

@pytest.fixture
async def test_user(db_session: AsyncSession) -> User:
    """Create test user."""
    user = User(
        email="test@example.com",
        username="testuser",
        hashed_password=get_password_hash("TestPass123!"),
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user

@pytest.fixture
def auth_headers(test_user: User) -> dict:
    """Create auth headers for authenticated requests."""
    from app.core.security import create_access_token
    
    token = create_access_token({"sub": str(test_user.id)})
    return {"Authorization": f"Bearer {token}"}
```

## Parametrized Test

```python
import pytest
from app.utils.validators import validate_password_strength

@pytest.mark.parametrize(
    "password,expected",
    [
        ("Test123!", True),
        ("Test123!@#", True),
        ("short", False),
        ("nouppercase123!", False),
        ("NOLOWERCASE123!", False),
        ("NoNumbers!", False),
        ("NoSpecial123", False),
    ],
)
def test_validate_password_strength(password: str, expected: bool):
    """Test password strength validation."""
    assert validate_password_strength(password) == expected
```

