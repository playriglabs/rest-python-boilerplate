"""Test cache TTL functionality."""

import pytest
from unittest.mock import AsyncMock

from app.core.cache import CacheManager


@pytest.mark.asyncio
async def test_cache_set_with_expire():
    """Test cache set with expiration."""
    cache_manager = CacheManager()
    mock_redis = AsyncMock()
    mock_redis.set.return_value = True
    cache_manager.redis = mock_redis
    
    result = await cache_manager.set("test_key", {"test": "value"}, expire=300)
    assert result is True
    # Verify set was called with ex parameter
    mock_redis.set.assert_called_once()
    call_args = mock_redis.set.call_args
    assert call_args[1]["ex"] == 300


@pytest.mark.asyncio
async def test_cache_set_without_expire():
    """Test cache set without expiration."""
    cache_manager = CacheManager()
    mock_redis = AsyncMock()
    mock_redis.set.return_value = True
    cache_manager.redis = mock_redis
    
    result = await cache_manager.set("test_key", {"test": "value"})
    assert result is True
    call_args = mock_redis.set.call_args
    assert call_args[1]["ex"] is None

