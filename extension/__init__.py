"""Blender Rich Presence extension entry point and lifecycle management."""

from __future__ import annotations

import atexit

import bpy
from bpy.app.handlers import persistent

from . import collector, preferences
from .rpc_client import DiscordRPCWorker
from .state import build_presence_payload

TIMER_INTERVAL = 2.0

_worker: DiscordRPCWorker | None = None
_registered = False


def _ensure_worker() -> DiscordRPCWorker:
    global _worker
    if _worker is None:
        _worker = DiscordRPCWorker()
        _worker.start()
    return _worker


def _is_worker_connected() -> bool:
    return _worker is not None and _worker.is_connected


def push_now() -> None:
    """Collect state on the main thread and queue it for the RPC worker."""
    if not _registered:
        return
    worker = _ensure_worker()
    settings = preferences.get_settings()
    online_allowed = bool(getattr(bpy.app, "online_access", True))

    if not online_allowed or not settings.enabled or not settings.discord_app_id:
        worker.enqueue_state(settings.discord_app_id, False, None)
        return

    snapshot = collector.collect_snapshot()
    payload = build_presence_payload(snapshot, settings)
    worker.enqueue_state(settings.discord_app_id, payload is not None, payload)


def _timer_tick() -> float | None:
    if not _registered:
        return None
    push_now()
    return TIMER_INTERVAL


@persistent
def _on_load_or_save(_scene: object = None, _depsgraph: object = None) -> None:
    collector.mark_activity()
    push_now()


@persistent
def _on_depsgraph_update(_scene: object = None, _depsgraph: object = None) -> None:
    collector.mark_activity()


@persistent
def _on_render_init(scene: bpy.types.Scene, depsgraph: object = None) -> None:
    collector.on_render_init(scene, depsgraph)
    push_now()


@persistent
def _on_render_pre(scene: bpy.types.Scene, depsgraph: object = None) -> None:
    collector.on_render_pre(scene, depsgraph)
    push_now()


@persistent
def _on_render_write(scene: bpy.types.Scene, depsgraph: object = None) -> None:
    collector.on_render_write(scene, depsgraph)
    push_now()


@persistent
def _on_render_complete(scene: bpy.types.Scene, depsgraph: object = None) -> None:
    collector.on_render_complete(scene, depsgraph)
    push_now()


@persistent
def _on_render_cancel(scene: bpy.types.Scene, depsgraph: object = None) -> None:
    collector.on_render_cancel(scene, depsgraph)
    push_now()


_HANDLERS: tuple[tuple[str, object], ...] = (
    ("load_post", _on_load_or_save),
    ("save_post", _on_load_or_save),
    ("depsgraph_update_post", _on_depsgraph_update),
    ("render_init", _on_render_init),
    ("render_pre", _on_render_pre),
    ("render_write", _on_render_write),
    ("render_complete", _on_render_complete),
    ("render_cancel", _on_render_cancel),
)


def _shutdown_worker() -> None:
    global _worker
    if _worker is not None:
        _worker.stop(timeout=2.0)
        _worker = None


def register() -> None:
    global _registered
    if _registered:
        return

    collector.reset_session()
    preferences.set_callbacks(push_now, _is_worker_connected)
    bpy.utils.register_class(preferences.BlenderRichPresencePreferences)

    for attr, fn in _HANDLERS:
        handler_list = getattr(bpy.app.handlers, attr)
        if fn not in handler_list:
            handler_list.append(fn)

    atexit.register(_shutdown_worker)
    _registered = True
    bpy.app.timers.register(_timer_tick, first_interval=1.0, persistent=True)


def unregister() -> None:
    global _registered
    _registered = False

    if bpy.app.timers.is_registered(_timer_tick):
        bpy.app.timers.unregister(_timer_tick)

    for attr, fn in _HANDLERS:
        handler_list = getattr(bpy.app.handlers, attr)
        if fn in handler_list:
            handler_list.remove(fn)

    atexit.unregister(_shutdown_worker)
    _shutdown_worker()
    preferences.set_callbacks(None, None)
    bpy.utils.unregister_class(preferences.BlenderRichPresencePreferences)
