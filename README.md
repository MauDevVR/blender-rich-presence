# Blender Rich Presence

[Español](README.md) · [English](docs/README.en.md) · [日本語](docs/README.ja.md) · [Français](docs/README.fr.md) · [한국어](docs/README.ko.md) · [简体中文](docs/README.zh-CN.md)

Extensión comunitaria no oficial para **Blender 4.2 LTS – 5.3** que muestra en tu perfil de Discord, en tiempo real, en qué proyecto estás trabajando y qué estás haciendo en Blender, junto con un botón **Install Me** para que otras personas puedan instalarla fácilmente.

> **Aviso de marca:** Esta es una extensión de terceros desarrollada por la comunidad y **no** es un producto oficial de Blender Foundation. El nombre y logotipo de Blender pertenecen a [blender.org](https://www.blender.org).

## Qué muestra en Discord

- **Proyecto actual:** nombre del archivo `.blend`, `"Proyecto sin guardar"` si aún no se ha guardado, o `"Proyecto privado"` si activas el modo privado.
- **Logo y versión de Blender:** imagen grande (`blender_logo`) con la versión exacta (`bpy.app.version_string`).
- **Workspace activo:** Layout, Modeling, Sculpting, UV Editing, Shading, Animation, Rendering, Compositing, Geometry Nodes, Scripting o tus workspaces personalizados.
- **Acción en tiempo real:**
  - Renderizando (`Renderizando (Frame X / Y)`).
  - Reproduciendo animación (`Reproduciendo animación`).
  - Estado inactivo tras unos minutos sin actividad (`Inactivo`).
  - Modo actual (Object, Edit, Sculpt, Weight Paint, Texture Paint, Pose, etc.) y última operación relevante (extruir, mover, rotar, esculpir, biselar, etc.).
- **Tiempo transcurrido** de la sesión.
- **Botón `"Install Me"`:** enlaza a la página de instalación (`https://maudevvr.github.io/blender-rich-presence/` por defecto).

## Compatibilidad

- **Blender:** `4.2 LTS` hasta `5.3` (formato oficial de Extension con `blender_manifest.toml`).
- **Sistemas operativos:** Windows, macOS y Linux.
- **Dependencias:** incluye el wheel puro `pypresence-4.6.2-py3-none-any.whl` dentro de la extensión (compatible con Python 3.11 de Blender 4.2–5.0 y Python 3.13 de Blender 5.1–5.3). El usuario final **no** necesita usar `pip`.

---

## Instalación

Tienes tres formas de instalarla desde la página oficial de la extensión: **https://maudevvr.github.io/blender-rich-presence/**

1. **Arrastrar y soltar (más rápido):** arrastra el botón de instalación desde la web directamente sobre la ventana de Blender y confirma cuando Blender lo solicite.
2. **Repositorio remoto (con actualizaciones automáticas):**
   - En Blender ve a `Edit > Preferences > Get Extensions`.
   - Haz clic en el menú de **Repositories** (`+`) > **Add Remote Repository**.
   - Pega la URL: `https://maudevvr.github.io/blender-rich-presence/repo/index.json`
   - Busca **Blender Rich Presence** e instálala.
3. **Descarga manual:** descarga el archivo `.zip` desde la página o desde [GitHub Releases](https://github.com/MauDevVR/blender-rich-presence/releases) y en Blender ve a `Edit > Preferences > Get Extensions > ⌄ > Install from Disk...`.

---

## Configurar Discord Developer Portal (opcional para forks)

La extensión **ya viene preconfigurada** con su Application ID integrado, por lo que funciona inmediatamente tras instalarla y activar el acceso en línea en Blender.

Si estás creando tu propio fork y quieres usar otra aplicación en Discord o personalizar los assets:

1. Entra a [Discord Developer Portal](https://discord.com/developers/applications) e inicia sesión.
2. Haz clic en **New Application**, ponle un nombre (por ejemplo, `Blender`) y acepta los términos.
3. En la pestaña **General Information**, copia el **Application ID**.
4. Descarga el logotipo oficial de Blender desde [blender.org/about/logo](https://www.blender.org/about/logo/) (respeta siempre las guías de marca: usa el logo oficial sin alterar colores, forma ni proporciones).
5. En el portal de Discord, entra en **Rich Presence > Art Assets** y haz clic en **Add Image(s)**:
   - Sube el logotipo de Blender (mínimo `512x512` px).
   - Ponle exactamente el nombre: **`blender_logo`** (en minúsculas).
   - Guarda los cambios. *(Discord puede tardar unos minutos en propagar la imagen).*
6. Actualiza `DEFAULT_DISCORD_APP_ID` en `extension/state.py` con tu **Application ID** y reconstruye el paquete con `python scripts/build.py`.

En Blender, asegúrate también de tener activado **Allow Online Access** en `Edit > Preferences > System > Network` si bloqueaste el acceso en línea globalmente.

> **Nota sobre el botón "Install Me":** Discord suele desactivar o no permitir hacer clic en los botones de tu *propio* perfil cuando te miras a ti mismo. Pide a un amigo o compruébalo desde otra cuenta para ver el botón funcionando normalmente.

---

## Preferencias disponibles

En `Edit > Preferences > Add-ons > Blender Rich Presence` puedes configurar:

- Activar o desactivar la presencia en cualquier momento.
- **Modo privado:** oculta el nombre del archivo `.blend`.
- Elegir qué campos mostrar (proyecto, versión, workspace, acción/modo, última operación, tiempo transcurrido y botón `"Install Me"`).
- Idioma de los textos en Discord y en las preferencias (**Español** / **English**).
- **URL** personalizada (`https://...`) del botón `"Install Me"`.

---

## Desarrollo local y empaquetado

```powershell
# 1. Crear entorno virtual con la misma versión de Python que tu Blender (3.13 en Blender 5.1-5.3, 3.11 en 4.2-5.0)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar dependencias de desarrollo (solo en el venv)
pip install -r requirements-dev.txt

# 3. Ejecutar pruebas unitarias (sin dependencia de bpy) y linter
pytest -v
ruff check extension scripts tests

# 4. Validar, empaquetar (.zip) y generar index.json con Blender
python scripts/build.py
```

Los artefactos generados quedarán en `dist/repo/` (`blender_rich_presence-<version>.zip` e `index.json`) y `dist/index.html`.

## Licencia

Distribuida bajo licencia **GPL-3.0-or-later**. Consulta [LICENSE](LICENSE) para más detalles.
