"""Test validators."""

import pytest

from app.utils.validators import validate_password_strength, validate_username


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


@pytest.mark.parametrize(
    "username,expected",
    [
        ("valid_user", True),
        ("valid-user", True),
        ("validuser123", True),
        ("ab", False),
        ("user@invalid", False),
        ("a" * 51, False),
    ],
)
def test_validate_username(username: str, expected: bool):
    """Test username validation."""
    assert validate_username(username) == expected
