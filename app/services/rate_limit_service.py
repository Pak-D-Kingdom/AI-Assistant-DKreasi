"""Small, dependency-free protection for chat endpoints.

The limiter deliberately keys requests by client, layer, and tenant/site. This keeps
one busy tenant from consuming another tenant's capacity. It is process-local; a
shared limiter should replace it when the API is deployed with multiple workers.
"""

import asyncio
import time
from collections import defaultdict, deque
from typing import Deque, Dict, Optional


class ChatRateLimiter:
    def __init__(self, window_seconds: int = 60) -> None:
        self.window_seconds = window_seconds
        self._hits: Dict[str, Deque[float]] = defaultdict(deque)
        self._lock = asyncio.Lock()

    async def retry_after(self, key: str, limit: int, now: Optional[float] = None) -> int:
        """Record a request and return seconds to wait, or zero when it is allowed."""
        timestamp = time.monotonic() if now is None else now

        async with self._lock:
            hits = self._hits[key]
            boundary = timestamp - self.window_seconds
            while hits and hits[0] <= boundary:
                hits.popleft()

            if len(hits) >= limit:
                return max(1, int(self.window_seconds - (timestamp - hits[0])) + 1)

            hits.append(timestamp)
            return 0
