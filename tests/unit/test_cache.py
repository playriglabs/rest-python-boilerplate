"""Test cache utilities."""

import json
from unittest.mock import AsyncMock, patch

import pytest

from app.core.cache import CacheManager


@pytest.fixture
def cache_manager():
    """Create cache manager instance."""
    return CacheManager()


@pytest.mark.asyncio
async def test_cache_connect(cache_manager):
    """Test cache connection."""
    with patch("app.core.cache.Redis") as mock_redis:
        mock_redis.from_url = AsyncMock(return_value=AsyncMock())
        await cache_manager.connect()
        assert cache_manager.redis is not None


@pytest.mark.asyncio
async def test_cache_disconnect(cache_manager):
    """Test cache disconnection."""
    cache_manager.redis = AsyncMock()
    await cache_manager.disconnect()
    cache_manager.redis.close.assert_called_once()


@pytest.mark.asyncio
async def test_cache_get_not_connected(cache_manager):
    """Test cache get when not connected."""
    result = await cache_manager.get("test_key")
    assert result is None


@pytest.mark.asyncio
async def test_cache_get_connected(cache_manager):
    """Test cache get when connected."""
    mock_redis = AsyncMock()
    mock_redis.get.return_value = json.dumps({"test": "value"})
    cache_manager.redis = mock_redis
    result = await cache_manager.get("test_key")
    assert result == {"test": "value"}


@pytest.mark.asyncio
async def test_cache_get_none(cache_manager):
    """Test cache get returns None when key doesn't exist."""
    mock_redis = AsyncMock()
    mock_redis.get.return_value = None
    cache_manager.redis = mock_redis
    result = await cache_manager.get("test_key")
    assert result is None


@pytest.mark.asyncio
async def test_cache_set_not_connected(cache_manager):
    """Test cache set when not connected."""
    result = await cache_manager.set("test_key", {"test": "value"})
    assert result is False


@pytest.mark.asyncio
async def test_cache_set_connected(cache_manager):
    """Test cache set when connected."""
    mock_redis = AsyncMock()
    mock_redis.set.return_value = True
    cache_manager.redis = mock_redis
    result = await cache_manager.set("test_key", {"test": "value"}, expire=60)
    assert result is True
    mock_redis.set.assert_called_once()


@pytest.mark.asyncio
async def test_cache_delete_not_connected(cache_manager):
    """Test cache delete when not connected."""
    result = await cache_manager.delete("test_key")
    assert result is False


@pytest.mark.asyncio
async def test_cache_delete_connected(cache_manager):
    """Test cache delete when connected."""
    mock_redis = AsyncMock()
    mock_redis.delete.return_value = 1
    cache_manager.redis = mock_redis
    result = await cache_manager.delete("test_key")
    assert result is True


@pytest.mark.asyncio
async def test_cache_exists_not_connected(cache_manager):
    """Test cache exists when not connected."""
    result = await cache_manager.exists("test_key")
    assert result is False


@pytest.mark.asyncio
async def test_cache_exists_connected(cache_manager):
    """Test cache exists when connected."""
    mock_redis = AsyncMock()
    mock_redis.exists.return_value = 1
    cache_manager.redis = mock_redis
    result = await cache_manager.exists("test_key")
    assert result is True


@pytest.mark.asyncio
async def test_cache_exists_false(cache_manager):
    """Test cache exists returns False when key doesn't exist."""
    mock_redis = AsyncMock()
    mock_redis.exists.return_value = 0
    cache_manager.redis = mock_redis
    result = await cache_manager.exists("test_key")
    assert result is False

