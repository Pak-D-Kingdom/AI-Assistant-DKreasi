import pytest

from app.services.rate_limit_service import ChatRateLimiter


@pytest.mark.asyncio
async def test_rate_limiter_scopes_requests_by_key_and_resets_after_window():
    limiter = ChatRateLimiter(window_seconds=60)

    assert await limiter.retry_after("tenant-a:visitor-a", limit=2, now=100.0) == 0
    assert await limiter.retry_after("tenant-a:visitor-a", limit=2, now=101.0) == 0
    assert await limiter.retry_after("tenant-a:visitor-a", limit=2, now=102.0) > 0

    assert await limiter.retry_after("tenant-b:visitor-a", limit=2, now=102.0) == 0
    assert await limiter.retry_after("tenant-a:visitor-a", limit=2, now=161.0) == 0
