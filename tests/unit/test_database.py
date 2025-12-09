"""Test database utilities."""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from app.core.database import (
    close_db,
    get_db,
    get_engine,
    get_session_maker,
    init_db,
)


@pytest.mark.asyncio
async def test_init_db():
    """Test database initialization."""
    with patch("app.core.database.get_engine") as mock_engine:
        mock_engine_instance = MagicMock()
        mock_engine.return_value = mock_engine_instance
        await init_db()
        # Verify engine was created
        assert mock_engine.called


@pytest.mark.asyncio
async def test_close_db():
    """Test database closing."""
    mock_engine_instance = AsyncMock()
    mock_engine_instance.dispose = AsyncMock()

    import app.core.database as db_module

    db_module.engine = mock_engine_instance

    await close_db()
    # Verify dispose was called if engine exists
    mock_engine_instance.dispose.assert_called_once()


def test_get_engine():
    """Test getting database engine."""
    import app.core.database as db_module

    # Reset engine to None to ensure it gets created
    original_engine = db_module.engine
    db_module.engine = None

    try:
        with patch("app.core.database.create_async_engine") as mock_create:
            mock_engine = MagicMock()
            mock_create.return_value = mock_engine
            result = get_engine()
            assert result is not None
            mock_create.assert_called_once()
    finally:
        # Restore original engine
        db_module.engine = original_engine


def test_get_session_maker():
    """Test getting session maker."""
    with patch("app.core.database.get_engine") as mock_get_engine:
        mock_engine = MagicMock()
        mock_get_engine.return_value = mock_engine
        result = get_session_maker()
        assert result is not None


@pytest.mark.asyncio
async def test_get_db():
    """Test getting database session."""
    mock_session = AsyncMock()
    mock_session_maker = MagicMock(return_value=mock_session)

    with patch("app.core.database.get_session_maker", return_value=mock_session_maker):
        async for session in get_db():
            assert session is not None
            break
