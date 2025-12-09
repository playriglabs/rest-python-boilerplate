"""Test security access token utilities."""

from datetime import timedelta

from app.core.security import create_access_token, decode_token


def test_create_access_token_with_expires_delta():
    """Test access token creation with custom expiry."""
    data = {"sub": "123"}
    expires_delta = timedelta(minutes=30)
    token = create_access_token(data, expires_delta=expires_delta)
    assert token is not None
    
    payload = decode_token(token)
    assert payload is not None
    assert payload["sub"] == "123"
    assert payload["type"] == "access"

