"""Test middleware."""

from unittest.mock import AsyncMock, MagicMock

import pytest
from fastapi import Request, status
from fastapi.responses import JSONResponse

from app.middleware.error_handler import error_handler_middleware


@pytest.mark.asyncio
async def test_error_handler_middleware_success():
    """Test error handler middleware with successful request."""
    request = MagicMock(spec=Request)
    mock_response = JSONResponse(content={"test": "data"})
    
    async def call_next(req):
        return mock_response
    
    result = await error_handler_middleware(request, call_next)
    assert result == mock_response


@pytest.mark.asyncio
async def test_error_handler_middleware_exception():
    """Test error handler middleware with exception."""
    request = MagicMock(spec=Request)
    
    async def call_next(req):
        raise ValueError("Test error")
    
    result = await error_handler_middleware(request, call_next)
    assert isinstance(result, JSONResponse)
    assert result.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
    result_data = result.body.decode()
    assert "Internal server error" in result_data

