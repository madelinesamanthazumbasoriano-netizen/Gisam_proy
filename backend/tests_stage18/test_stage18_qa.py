import asyncio
import time


def authorize(resource_user: str, token_user: str) -> bool:
    return resource_user == token_user


def redact(text: str) -> str:
    import re
    return re.sub(r'secret=[^\s]+', 'secret=[REDACTED]', text)


def test_cross_user_isolation():
    assert authorize('user_a', 'user_a')
    assert not authorize('user_a', 'user_b')


def test_secret_redaction():
    assert 'supersecret' not in redact('secret=supersecret')


def test_latency_budget_local():
    start = time.perf_counter()
    sum(range(10000))
    elapsed = time.perf_counter() - start
    assert elapsed < 1.0


def test_concurrent_simulation():
    async def work(i):
        await asyncio.sleep(0)
        return i * 2
    async def run():
        return await asyncio.gather(*(work(i) for i in range(50)))
    assert asyncio.run(run())[-1] == 98
