"""Test API dependencies."""

from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials

from app.api.dependencies import get_current_active_user, get_current_user


@pytest.mark.asyncio
async def test_get_current_user_valid_token():
    """Test get current user with valid token."""
    mock_credentials = MagicMock(spec=HTTPAuthorizationCredentials)
    mock_credentials.credentials = "valid_token"
    mock_db = MagicMock()
    
    mock_payload = {"sub": 123, "type": "access"}
    
    with patch("app.api.dependencies.decode_token", return_value=mock_payload):
        result = await get_current_user(mock_credentials, mock_db)
        assert result == {"id": 123}


@pytest.mark.asyncio
async def test_get_current_user_invalid_token():
    """Test get current user with invalid token."""
    mock_credentials = MagicMock(spec=HTTPAuthorizationCredentials)
    mock_credentials.credentials = "invalid_token"
    mock_db = MagicMock()
    
    with patch("app.api.dependencies.decode_token", return_value=None):
        with pytest.raises(HTTPException) as exc_info:
            await get_current_user(mock_credentials, mock_db)
        assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.asyncio
async def test_get_current_user_wrong_token_type():
    """Test get current user with wrong token type."""
    mock_credentials = MagicMock(spec=HTTPAuthorizationCredentials)
    mock_credentials.credentials = "refresh_token"
    mock_db = MagicMock()
    
    mock_payload = {"sub": 123, "type": "refresh"}
    
    with patch("app.api.dependencies.decode_token", return_value=mock_payload):
        with pytest.raises(HTTPException) as exc_info:
            await get_current_user(mock_credentials, mock_db)
        assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.asyncio
async def test_get_current_user_no_sub():
    """Test get current user with token missing sub."""
    mock_credentials = MagicMock(spec=HTTPAuthorizationCredentials)
    mock_credentials.credentials = "token"
    mock_db = MagicMock()
    
    mock_payload = {"type": "access"}
    
    with patch("app.api.dependencies.decode_token", return_value=mock_payload):
        with pytest.raises(HTTPException) as exc_info:
            await get_current_user(mock_credentials, mock_db)
        assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.asyncio
async def test_get_current_active_user():
    """Test get current active user."""
    mock_user = {"id": 123}
    
    result = await get_current_active_user(mock_user)
    assert result == mock_user

