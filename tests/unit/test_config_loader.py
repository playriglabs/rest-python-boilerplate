"""Test configuration loader utilities."""

import json
from pathlib import Path
from unittest.mock import mock_open, patch

import pytest

from app.utils.config_loader import (
    get_buffers_config,
    get_chains_config,
    get_contracts_config,
    load_json_config,
)


def test_load_json_config_success():
    """Test loading JSON config successfully."""
    test_data = {"key": "value", "nested": {"inner": "data"}}
    config_path = Path("app/config/test.json")
    
    with patch("builtins.open", mock_open(read_data=json.dumps(test_data))):
        with patch("pathlib.Path.exists", return_value=True):
            result = load_json_config("test.json")
            assert result == test_data


def test_load_json_config_file_not_found():
    """Test loading JSON config when file doesn't exist."""
    with patch("pathlib.Path.exists", return_value=False):
        with pytest.raises(FileNotFoundError):
            load_json_config("nonexistent.json")


def test_load_json_config_invalid_json():
    """Test loading JSON config with invalid JSON."""
    with patch("builtins.open", mock_open(read_data="invalid json")):
        with patch("pathlib.Path.exists", return_value=True):
            with pytest.raises(json.JSONDecodeError):
                load_json_config("invalid.json")


def test_get_chains_config():
    """Test getting chains configuration."""
    test_data = {"chains": ["chain1", "chain2"]}
    with patch("app.utils.config_loader.load_json_config", return_value=test_data):
        result = get_chains_config()
        assert result == test_data


def test_get_contracts_config():
    """Test getting contracts configuration."""
    test_data = {"contracts": {"token": "0x123"}}
    with patch("app.utils.config_loader.load_json_config", return_value=test_data):
        result = get_contracts_config()
        assert result == test_data


def test_get_buffers_config():
    """Test getting buffers configuration."""
    test_data = {"buffers": {"chain1": 100}}
    with patch("app.utils.config_loader.load_json_config", return_value=test_data):
        result = get_buffers_config()
        assert result == test_data

