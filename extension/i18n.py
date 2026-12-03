"""Localization strings (Spanish / English) for Rich Presence and Preferences."""

from __future__ import annotations

TEXTS: dict[str, dict[str, str]] = {
    "ES": {
        "unsaved": "Proyecto sin guardar",
        "private": "Proyecto privado",
        "idle": "Inactivo",
        "playing": "Reproduciendo animación",
        "rendering": "Renderizando (Frame {current} / {total})",
        # Preferences UI
        "pref_general": "General",
        "pref_enabled": "Activar Discord Rich Presence",
        "pref_language": "Idioma",
        "pref_private_mode": "Modo privado (ocultar nombre del proyecto)",
        "pref_fields": "Campos visibles",
        "pref_show_project": "Nombre del proyecto (.blend)",
        "pref_show_version": "Versión de Blender",
        "pref_show_workspace": "Pestaña / Workspace activo",
        "pref_show_action": "Acción y modo actual",
        "pref_show_last_op": "Última operación relevante",
        "pref_show_elapsed": "Tiempo transcurrido de la sesión",
        "pref_show_button": "Botón 'Install Me'",
        "pref_discord": "Configuración de Discord",
        "pref_app_id": "Application ID",
        "pref_button_url": "URL del botón 'Install Me'",
        "pref_status_connected": "Estado: Conectado a Discord",
        "pref_status_waiting": "Estado: Esperando a Discord (reconexión automática)",
        "pref_status_disabled": "Estado: Presencia desactivada",
        "pref_warn_online": "El acceso en línea está desactivado en Blender (Preferencias > Sistema > Red).",
        "pref_warn_app_id": "Introduce tu Application ID de Discord para activar Rich Presence.",
        "pref_warn_url": "La URL del botón debe empezar por https:// para mostrarse en Discord.",
    },
    "EN": {
        "unsaved": "Unsaved project",
        "private": "Private project",
        "idle": "Idle",
        "playing": "Playing animation",
        "rendering": "Rendering (Frame {current} / {total})",
        # Preferences UI
        "pref_general": "General",
        "pref_enabled": "Enable Discord Rich Presence",
        "pref_language": "Language",
        "pref_private_mode": "Private mode (hide project name)",
        "pref_fields": "Visible fields",
        "pref_show_project": "Project name (.blend)",
        "pref_show_version": "Blender version",
        "pref_show_workspace": "Active workspace tab",
        "pref_show_action": "Current action and mode",
        "pref_show_last_op": "Last relevant operation",
        "pref_show_elapsed": "Session elapsed time",
        "pref_show_button": "'Install Me' button",
        "pref_discord": "Discord Configuration",
        "pref_app_id": "Application ID",
        "pref_button_url": "'Install Me' button URL",
        "pref_status_connected": "Status: Connected to Discord",
        "pref_status_waiting": "Status: Waiting for Discord (auto-reconnect)",
        "pref_status_disabled": "Status: Presence disabled",
        "pref_warn_online": "Online Access is disabled in Blender (Preferences > System > Network).",
        "pref_warn_app_id": "Enter your Discord Application ID to enable Rich Presence.",
        "pref_warn_url": "Button URL must start with https:// to appear in Discord.",
    },
}

MODES: dict[str, dict[str, str]] = {
    "ES": {
        "OBJECT": "Modo Objeto",
        "EDIT_MESH": "Modo Edición",
        "EDIT_CURVE": "Editando curva",
        "EDIT_CURVES": "Editando curvas",
        "EDIT_SURFACE": "Editando superficie",
        "EDIT_TEXT": "Editando texto",
        "EDIT_ARMATURE": "Editando esqueleto",
        "EDIT_METABALL": "Editando metabola",
        "EDIT_LATTICE": "Editando jaula",
        "EDIT_GREASE_PENCIL": "Editando Grease Pencil",
        "EDIT_GPENCIL": "Editando Grease Pencil",
        "SCULPT": "Modo Esculpido",
        "SCULPT_CURVES": "Esculpiendo curvas",
        "SCULPT_GREASE_PENCIL": "Esculpiendo Grease Pencil",
        "SCULPT_GPENCIL": "Esculpiendo Grease Pencil",
        "PAINT_WEIGHT": "Pintura de Pesos",
        "WEIGHT_GREASE_PENCIL": "Pesos Grease Pencil",
        "WEIGHT_GPENCIL": "Pesos Grease Pencil",
        "PAINT_VERTEX": "Pintura de Vértices",
        "VERTEX_GREASE_PENCIL": "Vértices Grease Pencil",
        "VERTEX_GPENCIL": "Vértices Grease Pencil",
        "PAINT_TEXTURE": "Pintura de Texturas",
        "PAINT_GREASE_PENCIL": "Dibujando Grease Pencil",
        "PAINT_GPENCIL": "Dibujando Grease Pencil",
        "POSE": "Modo Pose",
        "PARTICLE": "Editando partículas",
    },
    "EN": {
        "OBJECT": "Object Mode",
        "EDIT_MESH": "Edit Mode",
        "EDIT_CURVE": "Editing Curve",
        "EDIT_CURVES": "Editing Curves",
        "EDIT_SURFACE": "Editing Surface",
        "EDIT_TEXT": "Editing Text",
        "EDIT_ARMATURE": "Editing Armature",
        "EDIT_METABALL": "Editing Metaball",
        "EDIT_LATTICE": "Editing Lattice",
        "EDIT_GREASE_PENCIL": "Edit Grease Pencil",
        "EDIT_GPENCIL": "Edit Grease Pencil",
        "SCULPT": "Sculpt Mode",
        "SCULPT_CURVES": "Sculpt Curves",
        "SCULPT_GREASE_PENCIL": "Sculpt Grease Pencil",
        "SCULPT_GPENCIL": "Sculpt Grease Pencil",
        "PAINT_WEIGHT": "Weight Paint",
        "WEIGHT_GREASE_PENCIL": "Weight Grease Pencil",
        "WEIGHT_GPENCIL": "Weight Grease Pencil",
        "PAINT_VERTEX": "Vertex Paint",
        "VERTEX_GREASE_PENCIL": "Vertex Grease Pencil",
        "VERTEX_GPENCIL": "Vertex Grease Pencil",
        "PAINT_TEXTURE": "Texture Paint",
        "PAINT_GREASE_PENCIL": "Draw Grease Pencil",
        "PAINT_GPENCIL": "Draw Grease Pencil",
        "POSE": "Pose Mode",
        "PARTICLE": "Particle Edit",
    },
}

OPERATORS: dict[str, dict[str, str]] = {
    "ES": {
        "TRANSFORM_OT_translate": "Moviendo",
        "TRANSFORM_OT_rotate": "Rotando",
        "TRANSFORM_OT_resize": "Escalando",
        "SCULPT_OT_brush_stroke": "Esculpiendo",
        "PAINT_OT_weight_paint": "Pintando pesos",
        "PAINT_OT_image_paint": "Pintando texturas",
        "PAINT_OT_vertex_paint": "Pintando vértices",
        "MESH_OT_bevel": "Biselando",
        "MESH_OT_loopcut_slide": "Cortando bucle",
        "MESH_OT_inset": "Insertando caras",
        "MESH_OT_subdivide": "Subdividiendo",
        "MESH_OT_knife_tool": "Cortando malla",
        "OBJECT_OT_modifier_add": "Añadiendo modificador",
        "OBJECT_OT_duplicate_move": "Duplicando",
        "UV_OT_unwrap": "Desplegando UVs",
        "NODE_OT_add_node": "Editando nodos",
        "ANIM_OT_keyframe_insert": "Insertando keyframe",
        "ANIM_OT_keyframe_insert_menu": "Insertando keyframe",
        "ANIM_OT_keyframe_insert_by_name": "Insertando keyframe",
    },
    "EN": {
        "TRANSFORM_OT_translate": "Moving",
        "TRANSFORM_OT_rotate": "Rotating",
        "TRANSFORM_OT_resize": "Scaling",
        "SCULPT_OT_brush_stroke": "Sculpting",
        "PAINT_OT_weight_paint": "Painting weights",
        "PAINT_OT_image_paint": "Painting textures",
        "PAINT_OT_vertex_paint": "Painting vertices",
        "MESH_OT_bevel": "Beveling",
        "MESH_OT_loopcut_slide": "Loop cutting",
        "MESH_OT_inset": "Insetting faces",
        "MESH_OT_subdivide": "Subdividing",
        "MESH_OT_knife_tool": "Knife cutting",
        "OBJECT_OT_modifier_add": "Adding modifier",
        "OBJECT_OT_duplicate_move": "Duplicating",
        "UV_OT_unwrap": "Unwrapping UVs",
        "NODE_OT_add_node": "Editing nodes",
        "ANIM_OT_keyframe_insert": "Inserting keyframe",
        "ANIM_OT_keyframe_insert_menu": "Inserting keyframe",
        "ANIM_OT_keyframe_insert_by_name": "Inserting keyframe",
    },
}

OPERATOR_PREFIXES: dict[str, tuple[tuple[str, str], ...]] = {
    "ES": (
        ("MESH_OT_extrude", "Extruyendo"),
        ("MESH_OT_primitive_", "Añadiendo malla"),
        ("GPENCIL_OT_draw", "Dibujando"),
        ("GREASE_PENCIL_OT_brush_stroke", "Dibujando"),
    ),
    "EN": (
        ("MESH_OT_extrude", "Extruding"),
        ("MESH_OT_primitive_", "Adding mesh"),
        ("GPENCIL_OT_draw", "Drawing"),
        ("GREASE_PENCIL_OT_brush_stroke", "Drawing"),
    ),
}


def normalize_lang(language: str) -> str:
    return "EN" if language.upper() == "EN" else "ES"


def tr(language: str, key: str, **kwargs: object) -> str:
    lang = normalize_lang(language)
    template = TEXTS[lang].get(key, TEXTS["ES"].get(key, key))
    return template.format(**kwargs) if kwargs else template


def tr_mode(language: str, mode: str) -> str:
    lang = normalize_lang(language)
    if mode in MODES[lang]:
        return MODES[lang][mode]
    return mode.replace("_", " ").title() if mode else tr(lang, "idle")


def tr_operator(language: str, op_id: str, op_name: str) -> str:
    lang = normalize_lang(language)
    if not op_id:
        return ""
    if op_id in OPERATORS[lang]:
        return OPERATORS[lang][op_id]
    for prefix, label in OPERATOR_PREFIXES[lang]:
        if op_id.startswith(prefix):
            return label
    return op_name.strip()
