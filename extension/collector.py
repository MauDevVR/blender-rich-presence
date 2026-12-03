"""Main-thread Blender state collector (only invoked from timers and handlers)."""

from __future__ import annotations

import os
import time

import bpy
from bpy.app.handlers import persistent

from .state import PresenceSnapshot, select_relevant_operator

IDLE_TIMEOUT_SECONDS = 180.0


class _SessionTracker:
    def __init__(self) -> None:
        self.session_start: int = int(time.time())
        self.last_activity_at: float = time.monotonic()
        self.last_fingerprint: tuple[object, ...] = ()
        self.render_active: bool = False
        self.render_frame: int = 1
        self.render_total: int = 1

    def reset(self) -> None:
        self.session_start = int(time.time())
        self.last_activity_at = time.monotonic()
        self.last_fingerprint = ()
        self.render_active = False
        self.render_frame = 1
        self.render_total = 1

    def mark_activity(self) -> None:
        self.last_activity_at = time.monotonic()


_tracker = _SessionTracker()


def reset_session() -> None:
    _tracker.reset()


def mark_activity() -> None:
    _tracker.mark_activity()


def _update_render_frames(scene: bpy.types.Scene | None) -> None:
    if scene is None:
        return
    _tracker.render_frame = int(getattr(scene, "frame_current", 1))
    _tracker.render_total = max(1, int(getattr(scene, "frame_end", 1)))


@persistent
def on_render_init(scene: bpy.types.Scene, _depsgraph: object = None) -> None:
    _tracker.render_active = True
    _update_render_frames(scene)
    _tracker.mark_activity()


@persistent
def on_render_pre(scene: bpy.types.Scene, _depsgraph: object = None) -> None:
    _tracker.render_active = True
    _update_render_frames(scene)
    _tracker.mark_activity()


@persistent
def on_render_write(scene: bpy.types.Scene, _depsgraph: object = None) -> None:
    _update_render_frames(scene)
    _tracker.mark_activity()


@persistent
def on_render_complete(_scene: bpy.types.Scene, _depsgraph: object = None) -> None:
    _tracker.render_active = False
    _tracker.mark_activity()


@persistent
def on_render_cancel(_scene: bpy.types.Scene, _depsgraph: object = None) -> None:
    _tracker.render_active = False
    _tracker.mark_activity()


def collect_snapshot() -> PresenceSnapshot:
    """Read current Blender context safely on the main thread."""
    filepath = getattr(bpy.data, "filepath", "") or ""
    blend_name = os.path.basename(filepath) if filepath else ""
    blender_version = getattr(bpy.app, "version_string", "") or ""

    context = bpy.context
    workspace_obj = getattr(context, "workspace", None)
    workspace = getattr(workspace_obj, "name", "") or ""
    mode = getattr(context, "mode", "OBJECT") or "OBJECT"

    screen_obj = getattr(context, "screen", None)
    is_playing = bool(getattr(screen_obj, "is_animation_playing", False))

    wm = getattr(context, "window_manager", None)
    raw_ops = getattr(wm, "operators", ()) if wm is not None else ()
    recent_ops = [
        (getattr(op, "bl_idname", ""), getattr(op, "name", ""))
        for op in list(raw_ops)[-10:]
    ]
    last_op_id, last_op_name = select_relevant_operator(recent_ops)

    now = time.monotonic()
    fingerprint = (blend_name, workspace, mode, last_op_id, is_playing, len(raw_ops))
    if fingerprint != _tracker.last_fingerprint:
        _tracker.last_fingerprint = fingerprint
        _tracker.last_activity_at = now

    is_idle = (
        not _tracker.render_active
        and not is_playing
        and (now - _tracker.last_activity_at) >= IDLE_TIMEOUT_SECONDS
    )

    return PresenceSnapshot(
        blend_name=blend_name,
        blender_version=blender_version,
        workspace=workspace,
        mode=mode,
        last_op_id=last_op_id,
        last_op_name=last_op_name,
        is_playing=is_playing,
        is_rendering=_tracker.render_active,
        render_frame=_tracker.render_frame,
        render_total_frames=_tracker.render_total,
        is_idle=is_idle,
        session_start=_tracker.session_start,
    )
