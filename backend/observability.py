from __future__ import annotations

import time
from collections import Counter

_started = time.time()
_requests = Counter()


def mark_request(route: str) -> None:
    _requests[route] += 1


def metrics() -> dict:
    return {
        "uptime_seconds": int(time.time() - _started),
        "requests": dict(_requests),
    }
