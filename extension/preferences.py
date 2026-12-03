"""Add-on preferences UI and settings extraction."""
# pyright: reportInvalidTypeForm=false

from collections.abc import Callable

import bpy
from bpy.props import BoolProperty, EnumProperty, StringProperty

from .i18n import tr
from .state import (
    DEFAULT_DISCORD_APP_ID,
    DEFAULT_INSTALL_URL,
    PresenceSettings,
    is_valid_https_url,
)

_on_change_callback: Callable[[], None] | None = None
_is_connected_callback: Callable[[], bool] | None = None


def set_callbacks(
    on_change: Callable[[], None] | None,
    is_connected: Callable[[], bool] | None,
) -> None:
    global _on_change_callback, _is_connected_callback
    _on_change_callback = on_change
    _is_connected_callback = is_connected


def _notify_change(_self: object, _context: object) -> None:
    if _on_change_callback is not None:
        _on_change_callback()


class BlenderRichPresencePreferences(bpy.types.AddonPreferences):
    bl_idname = __package__

    enabled: BoolProperty(
        name="Enable Discord Rich Presence",
        default=True,
        update=_notify_change,
    )  # type: ignore
    private_mode: BoolProperty(
        name="Private mode",
        default=False,
        update=_notify_change,
    )  # type: ignore
    language: EnumProperty(
        name="Language",
        items=[
            ("ES", "Español", "Interfaz y estados en español"),
            ("EN", "English", "Interface and statuses in English"),
        ],
        default="ES",
        update=_notify_change,
    )  # type: ignore
    show_project: BoolProperty(
        name="Project name",
        default=True,
        update=_notify_change,
    )  # type: ignore
    show_version: BoolProperty(
        name="Blender version",
        default=True,
        update=_notify_change,
    )  # type: ignore
    show_workspace: BoolProperty(
        name="Active workspace",
        default=True,
        update=_notify_change,
    )  # type: ignore
    show_action: BoolProperty(
        name="Current action",
        default=True,
        update=_notify_change,
    )  # type: ignore
    show_last_operation: BoolProperty(
        name="Last operation",
        default=True,
        update=_notify_change,
    )  # type: ignore
    show_elapsed_time: BoolProperty(
        name="Elapsed time",
        default=True,
        update=_notify_change,
    )  # type: ignore
    show_install_button: BoolProperty(
        name="'Install Me' button",
        default=True,
        update=_notify_change,
    )  # type: ignore
    discord_app_id: StringProperty(
        name="Discord Application ID",
        default=DEFAULT_DISCORD_APP_ID,
        subtype="NONE",
        update=_notify_change,
    )  # type: ignore
    install_button_url: StringProperty(
        name="'Install Me' URL",
        default=DEFAULT_INSTALL_URL,
        update=_notify_change,
    )  # type: ignore

    def draw(self, _context: bpy.types.Context) -> None:
        layout = self.layout
        lang = self.language

        if not getattr(bpy.app, "online_access", True):
            warn = layout.box()
            warn.alert = True
            warn.label(text=tr(lang, "pref_warn_online"), icon="ERROR")

        if not self.discord_app_id.strip():
            info = layout.box()
            info.label(text=tr(lang, "pref_warn_app_id"), icon="INFO")

        if self.show_install_button and not is_valid_https_url(self.install_button_url):
            url_warn = layout.box()
            url_warn.alert = True
            url_warn.label(text=tr(lang, "pref_warn_url"), icon="ERROR")

        # Status & General
        general = layout.box()
        general.label(text=tr(lang, "pref_general"), icon="SETTINGS")
        general.prop(self, "enabled", text=tr(lang, "pref_enabled"))
        general.prop(self, "language", text=tr(lang, "pref_language"))
        general.prop(self, "private_mode", text=tr(lang, "pref_private_mode"))

        if not self.enabled or not self.discord_app_id.strip():
            status_key, status_icon = "pref_status_disabled", "PAUSE"
        elif _is_connected_callback is not None and _is_connected_callback():
            status_key, status_icon = "pref_status_connected", "CHECKMARK"
        else:
            status_key, status_icon = "pref_status_waiting", "TIME"
        general.label(text=tr(lang, status_key), icon=status_icon)

        # Visible fields
        fields = layout.box()
        fields.label(text=tr(lang, "pref_fields"), icon="HIDE_OFF")
        col = fields.column(align=True)
        col.prop(self, "show_project", text=tr(lang, "pref_show_project"))
        col.prop(self, "show_version", text=tr(lang, "pref_show_version"))
        col.prop(self, "show_workspace", text=tr(lang, "pref_show_workspace"))
        col.prop(self, "show_action", text=tr(lang, "pref_show_action"))
        sub = col.column(align=True)
        sub.enabled = self.show_action
        sub.prop(self, "show_last_operation", text=tr(lang, "pref_show_last_op"))
        col.prop(self, "show_elapsed_time", text=tr(lang, "pref_show_elapsed"))
        col.prop(self, "show_install_button", text=tr(lang, "pref_show_button"))

        # Discord config
        discord_box = layout.box()
        discord_box.label(text=tr(lang, "pref_discord"), icon="URL")
        discord_box.prop(self, "discord_app_id", text=tr(lang, "pref_app_id"))
        discord_box.prop(self, "install_button_url", text=tr(lang, "pref_button_url"))


def get_settings(context: bpy.types.Context | None = None) -> PresenceSettings:
    ctx = context or bpy.context
    prefs = getattr(ctx, "preferences", None)
    addon = prefs.addons.get(__package__) if prefs is not None else None
    p = getattr(addon, "preferences", None)
    if p is None:
        return PresenceSettings()

    return PresenceSettings(
        enabled=bool(p.enabled),
        private_mode=bool(p.private_mode),
        show_project=bool(p.show_project),
        show_version=bool(p.show_version),
        show_workspace=bool(p.show_workspace),
        show_action=bool(p.show_action),
        show_last_operation=bool(p.show_last_operation),
        show_elapsed_time=bool(p.show_elapsed_time),
        show_install_button=bool(p.show_install_button),
        language=str(p.language),
        discord_app_id=str(p.discord_app_id).strip(),
        install_button_url=str(p.install_button_url).strip(),
    )
