"""Pure state modeling and Discord payload formatting (no bpy dependency)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from urllib.parse import urlparse

from .i18n import tr, tr_mode, tr_operator

LARGE_IMAGE_KEY = "blender_logo"
DEFAULT_DISCORD_APP_ID = "1578107221907345508"
DEFAULT_INSTALL_URL = "https://maudevvr.github.io/blender-rich-presence/"
INSTALL_BUTTON_LABEL = "Install Me"

IGNORED_OPERATOR_PREFIXES = (
    "VIEW3D_OT_rotate",
    "VIEW3D_OT_move",
    "VIEW3D_OT_zoom",
    "VIEW3D_OT_dolly",
    "VIEW3D_OT_pan",
    "VIEW3D_OT_select",
    "VIEW2D_OT_",
    "WM_OT_",
    "SCREEN_OT_",
    "PREFERENCES_OT_",
    "ED_OT_undo",
    "ED_OT_redo",
    "CONSOLE_OT_",
)


@dataclass(frozen=True)
class PresenceSnapshot:
    blend_name: str
    blender_version: str
    workspace: str
    mode: str
    last_op_id: str
    last_op_name: str
    is_playing: bool
    is_rendering: bool
    render_frame: int
    render_total_frames: int
    is_idle: bool
    session_start: int


@dataclass(frozen=True)
class PresenceSettings:
    enabled: bool = True
    private_mode: bool = False
    show_project: bool = True
    show_version: bool = True
    show_workspace: bool = True
    show_action: bool = True
    show_last_operation: bool = True
    show_elapsed_time: bool = True
    show_install_button: bool = True
    language: str = "ES"
    discord_app_id: str = DEFAULT_DISCORD_APP_ID
    install_button_url: str = DEFAULT_INSTALL_URL


def select_relevant_operator(operators: list[tuple[str, str]]) -> tuple[str, str]:
    """Return the most recent non-navigation operator (bl_idname, label)."""
    for op_id, op_name in reversed(operators):
        if not op_id:
            continue
        if op_id.startswith(IGNORED_OPERATOR_PREFIXES):
            continue
        return op_id, op_name
    return "", ""


def sanitize_discord_text(text: str, max_len: int = 128) -> str | None:
    """Ensure text satisfies Discord's 2..128 character constraint."""
    cleaned = " ".join(text.split())
    if len(cleaned) < 2:
        return None
    if len(cleaned) > max_len:
        return f"{cleaned[: max_len - 3].rstrip()}..."
    return cleaned


def is_valid_https_url(url: str) -> bool:
    stripped = url.strip()
    if not stripped or len(stripped) > 512:
        return False
    parsed = urlparse(stripped)
    return parsed.scheme == "https" and bool(parsed.netloc)


def build_presence_payload(
    snapshot: PresenceSnapshot,
    settings: PresenceSettings,
) -> dict[str, Any] | None:
    """Build a pypresence.Presence.update() keyword dict, or None when disabled."""
    if not settings.enabled:
        return None

    lang = settings.language
    detail_parts: list[str] = []

    if settings.show_project:
        if settings.private_mode:
            detail_parts.append(tr(lang, "private"))
        else:
            detail_parts.append(snapshot.blend_name or tr(lang, "unsaved"))

    if settings.show_workspace and snapshot.workspace:
        detail_parts.append(snapshot.workspace)

    if detail_parts:
        raw_details = " — ".join(detail_parts)
    elif settings.show_version and snapshot.blender_version:
        raw_details = f"Blender {snapshot.blender_version}"
    else:
        raw_details = "Blender"

    state_text: str | None = None
    if settings.show_action:
        if snapshot.is_rendering:
            total = max(1, snapshot.render_total_frames)
            current = max(1, snapshot.render_frame)
            state_text = tr(lang, "rendering", current=current, total=total)
        elif snapshot.is_playing:
            state_text = tr(lang, "playing")
        elif snapshot.is_idle:
            state_text = tr(lang, "idle")
        else:
            mode_label = tr_mode(lang, snapshot.mode)
            op_label = (
                tr_operator(lang, snapshot.last_op_id, snapshot.last_op_name)
                if settings.show_last_operation
                else ""
            )
            state_text = f"{mode_label} · {op_label}" if op_label else mode_label

    version_text = (
        f"Blender {snapshot.blender_version}"
        if settings.show_version and snapshot.blender_version
        else "Blender"
    )

    payload: dict[str, Any] = {
        "large_image": LARGE_IMAGE_KEY,
        "large_text": sanitize_discord_text(version_text) or "Blender",
    }

    details = sanitize_discord_text(raw_details)
    if details:
        payload["details"] = details

    if state_text:
        sanitized_state = sanitize_discord_text(state_text)
        if sanitized_state:
            payload["state"] = sanitized_state

    if settings.show_elapsed_time and snapshot.session_start > 0:
        payload["start"] = int(snapshot.session_start)

    button_url = settings.install_button_url.strip()
    if settings.show_install_button and is_valid_https_url(button_url):
        payload["buttons"] = [{"label": INSTALL_BUTTON_LABEL, "url": button_url}]

    return payload
