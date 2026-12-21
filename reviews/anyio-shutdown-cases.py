"""Independent shutdown-error probes for AnyIO's logging proposal #1568.

On both pinned revisions all four tests pass. With ERROR-level CLI logging,
only the proposed patch reports the task and async-generator shutdown errors.
"""

from __future__ import annotations

import asyncio
from collections.abc import AsyncGenerator

import pytest

from anyio.lowlevel import checkpoint

pending_tasks: list[asyncio.Task[None]] = []
pending_generators: list[AsyncGenerator[None, None]] = []


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.mark.anyio
async def test_01_background_task_error_is_reported_at_shutdown() -> None:
    started = asyncio.Event()
    release = asyncio.Event()

    async def worker() -> None:
        started.set()
        try:
            await release.wait()
        finally:
            raise ValueError("review-task-shutdown")

    pending_tasks.append(asyncio.create_task(worker()))
    await started.wait()


@pytest.mark.anyio
async def test_02_runner_works_after_task_shutdown_error() -> None:
    await checkpoint()
    assert asyncio.get_running_loop().is_running()


@pytest.mark.anyio
async def test_03_generator_error_is_reported_at_shutdown() -> None:
    async def source() -> AsyncGenerator[None, None]:
        try:
            yield None
        finally:
            raise RuntimeError("review-generator-shutdown")

    generator = source()
    pending_generators.append(generator)
    await anext(generator)


@pytest.mark.anyio
async def test_04_runner_works_after_generator_shutdown_error() -> None:
    await checkpoint()
    assert asyncio.get_running_loop().is_running()
