"""Test security utilities."""
import pytest

from app.core.security import (
    create_access_token,
    decode_token,
    get_password_hash,
    verify_password,
)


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


def test_create_access_token():
    """Test JWT token creation."""
    data = {"sub": "123"}
    token = create_access_token(data)
    assert token is not None
    assert isinstance(token, str)


def test_decode_token():
    """Test JWT token decoding."""
    data = {"sub": "123"}
    token = create_access_token(data)
    payload = decode_token(token)
    assert payload is not None
    assert payload["sub"] == "123"
    assert payload["type"] == "access"

