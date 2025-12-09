"""Test logging utilities."""

import logging
from unittest.mock import MagicMock, patch

import pytest

from app.core.logging import InterceptHandler, setup_logging


def test_intercept_handler():
    """Test intercept handler."""
    handler = InterceptHandler()
    record = logging.LogRecord(
        name="test",
        level=logging.INFO,
        pathname="test.py",
        lineno=1,
        msg="Test message",
        args=(),
        exc_info=None,
    )
    
    with patch("app.core.logging.logger") as mock_logger:
        handler.emit(record)
        mock_logger.opt.assert_called_once()


def test_intercept_handler_with_exception():
    """Test intercept handler with exception."""
    handler = InterceptHandler()
    record = logging.LogRecord(
        name="test",
        level=logging.ERROR,
        pathname="test.py",
        lineno=1,
        msg="Test error",
        args=(),
        exc_info=(ValueError, ValueError("test"), None),
    )
    
    with patch("app.core.logging.logger") as mock_logger:
        handler.emit(record)
        mock_logger.opt.assert_called_once()


def test_setup_logging():
    """Test logging setup."""
    with patch("app.core.logging.logging.root") as mock_root:
        with patch("app.core.logging.logger.configure") as mock_configure:
            setup_logging()
            # Verify handlers were set
            assert mock_root.handlers is not None
            mock_configure.assert_called_once()

