"""Unit tests for Blender Rich Presence core logic (no bpy required)."""

from __future__ import annotations

import sys
import time
import types
from pathlib import Path
from typing import Any, ClassVar

# Allow importing pure-Python submodules from extension/ without loading extension/__init__.py (which imports bpy)
ROOT_DIR = Path(__file__).resolve().parent.parent
EXT_DIR = ROOT_DIR / "extension"
if "extension" not in sys.modules:
    pkg = types.ModuleType("extension")
    pkg.__path__ = [str(EXT_DIR)]
    sys.modules["extension"] = pkg

from extension.rpc_client import DiscordRPCWorker
from extension.state import (
    DEFAULT_INSTALL_URL,
    INSTALL_BUTTON_LABEL,
    LARGE_IMAGE_KEY,
    PresenceSettings,
    PresenceSnapshot,
    build_presence_payload,
    is_valid_https_url,
    sanitize_discord_text,
    select_relevant_operator,
)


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


def _wait_until(predicate: Any, timeout: float = 2.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(0.02)
    return False


def _sample_snapshot(**overrides: Any) -> PresenceSnapshot:
    base: dict[str, Any] = {
        "blend_name": "character.blend",
        "blender_version": "5.2.5",
        "workspace": "Modeling",
        "mode": "EDIT_MESH",
        "last_op_id": "MESH_OT_extrude_region_move",
        "last_op_name": "Extrude Region and Move",
        "is_playing": False,
        "is_rendering": False,
        "render_frame": 1,
        "render_total_frames": 250,
        "is_idle": False,
        "session_start": 1700000000,
    }
    base.update(overrides)
    return PresenceSnapshot(**base)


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
        assert _wait_until(
            lambda: len(FakePresence.instances) == 1 and len(FakePresence.instances[0].updates) == 1
        )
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

        now[0] = 141.0
        assert _wait_until(lambda: len(FakePresence.instances[0].updates) == 3)
        assert FakePresence.instances[0].updates[-1] == payload3

        # Disabling clears and closes cleanly
        worker.enqueue_state("1234567890", False, None)
        assert _wait_until(
            lambda: FakePresence.instances[0].cleared >= 1 and FakePresence.instances[0].closed
        )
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
        assert _wait_until(
            lambda: worker.is_connected and len(FakePresence.instances[-1].updates) == 1
        )

        # Simulate Discord closing mid-session
        FakePresence.fail_update = True
        now[0] = 35.0
        worker.enqueue_state("999999", True, {"details": "scene.blend", "state": "Edit Mode"})
        assert _wait_until(lambda: not worker.is_connected)

        # Discord comes back
        FakePresence.fail_update = False
        now[0] = 50.0
        assert _wait_until(
            lambda: worker.is_connected and len(FakePresence.instances[-1].updates) == 1
        )
        assert FakePresence.instances[-1].updates[0]["state"] == "Edit Mode"
    finally:
        worker.stop()


def test_build_payload_spanish_and_english() -> None:
    snap = _sample_snapshot()
    es = build_presence_payload(snap, PresenceSettings(language="ES"))
    assert es is not None
    assert es["details"] == "character.blend — Modeling"
    assert es["state"] == "Modo Edición · Extruyendo"
    assert es["large_image"] == LARGE_IMAGE_KEY
    assert es["large_text"] == "Blender 5.2.5"
    assert es["start"] == 1700000000
    assert es["buttons"] == [{"label": INSTALL_BUTTON_LABEL, "url": DEFAULT_INSTALL_URL}]

    en = build_presence_payload(snap, PresenceSettings(language="EN"))
    assert en is not None
    assert en["state"] == "Edit Mode · Extruding"


def test_build_payload_unsaved_private_and_disabled() -> None:
    snap = _sample_snapshot(blend_name="", workspace="Mi Workspace")

    unsaved = build_presence_payload(snap, PresenceSettings(language="ES"))
    assert unsaved is not None
    assert unsaved["details"] == "Proyecto sin guardar — Mi Workspace"

    private = build_presence_payload(snap, PresenceSettings(private_mode=True, language="ES"))
    assert private is not None
    assert private["details"] == "Proyecto privado — Mi Workspace"

    assert build_presence_payload(snap, PresenceSettings(enabled=False)) is None


def test_build_payload_action_priorities_and_field_toggles() -> None:
    # Render > Playback > Idle > Mode+Op
    rendering = build_presence_payload(
        _sample_snapshot(is_rendering=True, is_playing=True, is_idle=True, render_frame=12, render_total_frames=240),
        PresenceSettings(language="ES"),
    )
    assert rendering is not None
    assert rendering["state"] == "Renderizando (Frame 12 / 240)"

    playing = build_presence_payload(
        _sample_snapshot(is_playing=True, is_idle=True),
        PresenceSettings(language="EN"),
    )
    assert playing is not None
    assert playing["state"] == "Playing animation"

    idle = build_presence_payload(
        _sample_snapshot(is_idle=True),
        PresenceSettings(language="ES"),
    )
    assert idle is not None
    assert idle["state"] == "Inactivo"

    minimal = build_presence_payload(
        _sample_snapshot(),
        PresenceSettings(
            show_project=False,
            show_version=False,
            show_workspace=False,
            show_action=False,
            show_elapsed_time=False,
            show_install_button=False,
        ),
    )
    assert minimal == {"large_image": LARGE_IMAGE_KEY, "large_text": "Blender", "details": "Blender"}


def test_operator_filtering_and_text_sanitization() -> None:
    ops = [
        ("MESH_OT_bevel", "Bevel"),
        ("VIEW3D_OT_rotate", "Rotate View"),
        ("WM_OT_window_fullscreen_toggle", "Toggle Fullscreen"),
    ]
    assert select_relevant_operator(ops) == ("MESH_OT_bevel", "Bevel")
    assert select_relevant_operator([("VIEW3D_OT_zoom", "Zoom")]) == ("", "")

    assert sanitize_discord_text("a") is None
    assert len(sanitize_discord_text("x" * 200) or "") == 128
    assert is_valid_https_url(DEFAULT_INSTALL_URL)
    assert not is_valid_https_url("http://insecure.example.com")
    assert not is_valid_https_url("not-a-url")
