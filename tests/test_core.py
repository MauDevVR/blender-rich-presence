"""Unit tests for Blender Rich Presence core logic (no bpy required)."""

from __future__ import annotations

import sys
import time
from pathlib import Path
from typing import Any, ClassVar

# Allow importing the extension package directly without installing into site-packages
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from extension.rpc_client import DiscordRPCWorker


class FakePresence:
    """In-memory pypresence.Presence substitute for testing."""

    instances: ClassVar[list[FakePresence]] = []
    fail_connect = False
    fail_update = False

    def __init__(self, client_id: str) -> None:
        self.client_id = client_id
        self.connected = False
        self.closed = False
        self.cleared = 0
        self.updates: list[dict[str, Any]] = []
        FakePresence.instances.append(self)

    def connect(self) -> None:
        if FakePresence.fail_connect:
            raise ConnectionRefusedError("Discord not running")
        self.connected = True

    def update(self, **kwargs: Any) -> None:
        if FakePresence.fail_update:
            raise BrokenPipeError("Discord disconnected")
        self.updates.append(kwargs)

    def clear(self) -> None:
        self.cleared += 1

    def close(self) -> None:
        self.closed = True
        self.connected = False


def _wait_until(predicate, timeout: float = 2.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(0.02)
    return False


def test_rpc_worker_connects_updates_rate_limits_and_clears() -> None:
    FakePresence.instances = []
    FakePresence.fail_connect = False
    FakePresence.fail_update = False

    now = [100.0]
    worker = DiscordRPCWorker(
        presence_factory=FakePresence,
        min_update_interval=15.0,
        clock=lambda: now[0],
    )
    worker.start()
    try:
        payload1 = {"details": "cube.blend", "state": "Modo Objeto"}
        worker.enqueue_state("1234567890", True, payload1)
        assert _wait_until(lambda: len(FakePresence.instances) == 1 and len(FakePresence.instances[0].updates) == 1)
        assert worker.is_connected

        # Same payload should never trigger another update even after 15s
        now[0] = 120.0
        worker.enqueue_state("1234567890", True, dict(payload1))
        time.sleep(0.1)
        assert len(FakePresence.instances[0].updates) == 1

        # Changed payload after 15s (100 -> 125) updates immediately
        payload2 = {"details": "cube.blend", "state": "Modo Edición"}
        now[0] = 125.0
        worker.enqueue_state("1234567890", True, payload2)
        assert _wait_until(lambda: len(FakePresence.instances[0].updates) == 2)

        # Changed payload before 15s (125 -> 130) is held until interval elapses
        payload3 = {"details": "cube.blend", "state": "Esculpiendo"}
        now[0] = 130.0
        worker.enqueue_state("1234567890", True, payload3)
        time.sleep(0.1)
        assert len(FakePresence.instances[0].updates) == 2

        now[0] = 141.0  # 16s after 125.0
        assert _wait_until(lambda: len(FakePresence.instances[0].updates) == 3)
        assert FakePresence.instances[0].updates[-1] == payload3

        # Disabling clears and closes cleanly
        worker.enqueue_state("1234567890", False, None)
        assert _wait_until(lambda: FakePresence.instances[0].cleared >= 1 and FakePresence.instances[0].closed)
        assert not worker.is_connected
    finally:
        worker.stop()


def test_rpc_worker_reconnects_after_discord_restart() -> None:
    FakePresence.instances = []
    FakePresence.fail_connect = True
    FakePresence.fail_update = False

    now = [10.0]
    worker = DiscordRPCWorker(
        presence_factory=FakePresence,
        min_update_interval=15.0,
        clock=lambda: now[0],
    )
    worker.start()
    try:
        payload = {"details": "scene.blend", "state": "Layout"}
        worker.enqueue_state("999999", True, payload)
        assert _wait_until(lambda: len(FakePresence.instances) == 1)
        assert not worker.is_connected

        # Discord starts up after backoff
        FakePresence.fail_connect = False
        now[0] = 16.0
        assert _wait_until(lambda: worker.is_connected and len(FakePresence.instances[-1].updates) == 1)

        # Simulate Discord closing mid-session
        FakePresence.fail_update = True
        now[0] = 35.0
        worker.enqueue_state("999999", True, {"details": "scene.blend", "state": "Edit Mode"})
        assert _wait_until(lambda: not worker.is_connected)

        # Discord comes back
        FakePresence.fail_update = False
        now[0] = 50.0
        assert _wait_until(lambda: worker.is_connected and len(FakePresence.instances[-1].updates) == 1)
        assert FakePresence.instances[-1].updates[0]["state"] == "Edit Mode"
    finally:
        worker.stop()
