"""Test security utilities."""

from unittest.mock import patch

import pytest

from app.core.security import (
    create_access_token,
    decode_token,
    get_password_hash,
    verify_password,
)


@pytest.mark.skip(reason="bcrypt/passlib compatibility issue with Python 3.14")
def test_password_hashing():
    """Test password hashing."""
    password = "testpassword123"
    hashed = get_password_hash(password)
    assert hashed != password
    assert verify_password(password, hashed)


@pytest.mark.skip(reason="bcrypt/passlib compatibility issue with Python 3.14")
def test_password_verification_fails():
    """Test password verification fails with wrong password."""
    password = "testpassword123"
    wrong_password = "wrongpassword"
    hashed = get_password_hash(password)
    assert not verify_password(wrong_password, hashed)


def test_password_hashing_mocked():
    """Test password hashing with mock."""
    password = "testpassword123"
    with patch("app.core.security.pwd_context") as mock_pwd:
        mock_pwd.hash.return_value = "$2b$12$hashedpassword"
        hashed = get_password_hash(password)
        assert hashed == "$2b$12$hashedpassword"
        mock_pwd.hash.assert_called_once_with(password)


def test_password_verification_mocked():
    """Test password verification with mock."""
    password = "testpassword123"
    hashed = "$2b$12$hashedpassword"
    with patch("app.core.security.pwd_context") as mock_pwd:
        mock_pwd.verify.return_value = True
        result = verify_password(password, hashed)
        assert result is True
        mock_pwd.verify.assert_called_once_with(password, hashed)


def test_password_verification_fails_mocked():
    """Test password verification fails with wrong password."""
    wrong_password = "wrongpassword"
    hashed = "$2b$12$hashedpassword"
    with patch("app.core.security.pwd_context") as mock_pwd:
        mock_pwd.verify.return_value = False
        result = verify_password(wrong_password, hashed)
        assert result is False
        mock_pwd.verify.assert_called_once_with(wrong_password, hashed)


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
