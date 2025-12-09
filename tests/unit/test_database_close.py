"""Test database close functionality."""

from unittest.mock import AsyncMock, MagicMock

import pytest

from app.core.database import close_db


@pytest.mark.asyncio
async def test_close_db_with_engine():
    """Test closing database when engine exists."""
    # Mock engine to be truthy
    mock_engine_instance = MagicMock()
    mock_engine_instance.dispose = AsyncMock()

    # Set the global engine
    import app.core.database as db_module

    db_module.engine = mock_engine_instance

    await close_db()
    mock_engine_instance.dispose.assert_called_once()


@pytest.mark.asyncio
async def test_close_db_without_engine():
    """Test closing database when engine doesn't exist."""
    import app.core.database as db_module

    db_module.engine = None

    # Should not raise error
    await close_db()
