"""Test security refresh token utilities."""

from datetime import timedelta

from app.core.security import create_refresh_token, decode_token


def test_create_refresh_token():
    """Test refresh token creation."""
    data = {"sub": "123"}
    token = create_refresh_token(data)
    assert token is not None
    assert isinstance(token, str)


def test_create_refresh_token_with_expires_delta():
    """Test refresh token creation with custom expiry."""
    data = {"sub": "123"}
    expires_delta = timedelta(days=7)
    token = create_refresh_token(data, expires_delta=expires_delta)
    assert token is not None
    
    payload = decode_token(token)
    assert payload is not None
    assert payload["sub"] == "123"
    assert payload["type"] == "refresh"


def test_decode_refresh_token():
    """Test refresh token decoding."""
    data = {"sub": "123"}
    token = create_refresh_token(data)
    payload = decode_token(token)
    assert payload is not None
    assert payload["sub"] == "123"
    assert payload["type"] == "refresh"


def test_decode_invalid_token():
    """Test decoding invalid token."""
    payload = decode_token("invalid_token")
    assert payload is None

