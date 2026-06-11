"""
Rate Limiter Service — Sliding Window Log Algorithm
=====================================================
Production-grade rate limiter built with FastAPI.

Architecture Decisions (Interview Talking Points):
- Sliding Window Log over Fixed Window: eliminates burst-at-boundary vulnerability
  by tracking individual request timestamps instead of aggregate counts.
- asyncio.Lock: prevents race conditions on concurrent state mutations
  without the overhead of multiprocessing locks.
- time.monotonic(): immune to NTP drift and wall-clock adjustments.
- Structured logging: machine-parseable logs for observability pipelines.

Complexity Analysis:
- check_rate_limit: O(k) where k = requests in current window (bounded by max_requests)
- create_limit: O(1) dict insertion
- Space: O(u * k) where u = unique users, k = max requests per window
"""

import asyncio
import logging
import time
from collections import defaultdict
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

# ──────────────────────────────────────────────
# Structured Logging (replaces print statements)
# ──────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger("rate_limiter")

# ──────────────────────────────────────────────
# Application
# ──────────────────────────────────────────────
app = FastAPI(
    title="Rate Limiter Service",
    version="0.2.0",
    description="Sliding Window Log rate limiter with O(1) config lookup and O(k) request checks.",
)

# ──────────────────────────────────────────────
# Monotonic Clock Anchor
# ──────────────────────────────────────────────
# We anchor monotonic time to wall-clock time once at startup.
# All subsequent measurements use monotonic offsets from this anchor.
# This gives us NTP-drift immunity while still returning human-readable reset_at times.
_WALL_ANCHOR = time.time()
_MONO_ANCHOR = time.monotonic()


def _now_monotonic() -> float:
    """Return current time using monotonic clock, anchored to wall-clock at startup."""
    return _WALL_ANCHOR + (time.monotonic() - _MONO_ANCHOR)


# ──────────────────────────────────────────────
# Models
# ──────────────────────────────────────────────
class LimitConfigRequest(BaseModel):
    endpoint: str = Field(..., pattern=r"^/[a-z0-9/_-]+$")
    max_requests: int = Field(..., gt=0)
    window_seconds: Literal[60, 300, 3600]


class CheckRequest(BaseModel):
    user_id: str = Field(..., min_length=1)
    endpoint: str = Field(..., pattern=r"^/[a-z0-9/_-]+$")


class CheckResponse(BaseModel):
    allowed: bool
    remaining: int
    reset_at: datetime
    current_count: int
    window_seconds: int


# ──────────────────────────────────────────────
# Storage Layer (in-memory, swappable to Redis/PG)
# ──────────────────────────────────────────────
# O(1) lookup for rate limit configurations
limits_db: dict[str, LimitConfigRequest] = {}

# Sliding Window Log: stores sorted list of request timestamps per user per endpoint
# Structure: { endpoint: { user_id: [timestamp_1, timestamp_2, ...] } }
request_logs: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))

# Mutex for concurrent state mutations — prevents race conditions
# where two concurrent requests could both read count=4, both increment,
# resulting in 6 requests when max is 5.
_state_lock = asyncio.Lock()

# Metrics counters
_metrics = {
    "total_checks": 0,
    "total_allowed": 0,
    "total_denied": 0,
    "total_limits_created": 0,
}


# ──────────────────────────────────────────────
# Endpoints
# ──────────────────────────────────────────────
@app.get("/")
async def root():
    return {"creator": "Mr. Prateek A Bidve", "service": "rate-limiter", "version": "0.2.0"}


@app.get("/health")
async def health():
    """Liveness probe for container orchestrators."""
    return {"status": "healthy", "timestamp": datetime.now(timezone.utc).isoformat()}


@app.get("/metrics")
async def metrics():
    """Observability endpoint — exposes operational counters."""
    return {
        **_metrics,
        "active_endpoints": len(limits_db),
        "tracked_users": sum(len(users) for users in request_logs.values()),
    }


@app.post("/limits", status_code=201)
async def create_limit(config: LimitConfigRequest):
    """Register a rate limit configuration for an endpoint. O(1) insertion."""
    limits_db[config.endpoint] = config
    _metrics["total_limits_created"] += 1
    logger.info(
        "Limit created: endpoint=%s max_requests=%d window=%ds",
        config.endpoint,
        config.max_requests,
        config.window_seconds,
    )
    return config


@app.get("/limits/{endpoint:path}")
async def get_limit(endpoint: str):
    """Retrieve rate limit configuration. O(1) dict lookup."""
    if not endpoint.startswith("/"):
        endpoint = f"/{endpoint}"

    if endpoint not in limits_db:
        raise HTTPException(status_code=404, detail="Limit not found")

    return limits_db[endpoint]


@app.post("/check", response_model=CheckResponse)
async def check_rate_limit(req: CheckRequest):
    """
    Sliding Window Log Algorithm
    =============================
    Instead of counting requests in a fixed time bucket, we store
    the timestamp of each individual request in a sorted log.

    On each check:
    1. Compute window_start = now - window_seconds
    2. Evict all timestamps older than window_start (O(k) scan, bounded by max_requests)
    3. If len(remaining_timestamps) < max_requests → ALLOW, append timestamp
    4. Else → DENY

    Advantage over Fixed Window:
    - No burst-at-boundary vulnerability. A user who sends 100 requests
      at 11:59:59 and 100 at 12:00:01 is correctly counted as 200 in
      any sliding 60-second window, not split across two fixed buckets.
    """
    # O(1) config lookup
    if req.endpoint not in limits_db:
        raise HTTPException(status_code=404, detail="Endpoint not configured")

    config = limits_db[req.endpoint]
    now = _now_monotonic()
    window_start = now - config.window_seconds
    reset_at = datetime.fromtimestamp(now + config.window_seconds, tz=timezone.utc)

    async with _state_lock:
        # Get the request log for this user+endpoint combination
        user_log = request_logs[req.endpoint][req.user_id]

        # Evict expired timestamps — O(k) where k is bounded by max_requests
        # We find the first index that's within the window and slice from there.
        # Since the list is append-only (sorted), we can binary-search or scan.
        # For max_requests <= 3600, linear scan is faster than bisect overhead.
        eviction_index = 0
        for i, ts in enumerate(user_log):
            if ts > window_start:
                eviction_index = i
                break
        else:
            # All timestamps are expired (or list is empty)
            eviction_index = len(user_log)

        # Slice away expired entries (O(k) list rebuild, bounded)
        user_log = user_log[eviction_index:]

        current_count = len(user_log)
        allowed = current_count < config.max_requests

        if allowed:
            user_log.append(now)
            current_count += 1
            _metrics["total_allowed"] += 1
        else:
            _metrics["total_denied"] += 1

        # Write back the cleaned log
        request_logs[req.endpoint][req.user_id] = user_log
        _metrics["total_checks"] += 1

    remaining = max(0, config.max_requests - current_count)

    logger.info(
        "Rate check: endpoint=%s user=%s allowed=%s remaining=%d count=%d/%d",
        req.endpoint,
        req.user_id,
        allowed,
        remaining,
        current_count,
        config.max_requests,
    )

    return CheckResponse(
        allowed=allowed,
        remaining=remaining,
        reset_at=reset_at,
        current_count=current_count,
        window_seconds=config.window_seconds,
    )
