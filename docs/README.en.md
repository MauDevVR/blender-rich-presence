# Blender Rich Presence

[Español](../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

Unofficial community extension for **Blender 4.2 LTS – 5.3** that displays your active project and real-time Blender activity on your Discord profile, along with an **Install Me** button so others can easily install it.

> **Trademark Notice:** This is a third-party community extension and is **not** an official Blender Foundation product. The Blender name and logo belong to [blender.org](https://www.blender.org).

## What It Shows on Discord

- **Current project:** `.blend` file name, `"Unsaved project"` (or `"Proyecto sin guardar"` in Spanish) if not yet saved, or `"Private project"` when Private Mode is enabled.
- **Blender logo and version:** large image (`blender_logo`) with the exact version (`bpy.app.version_string`).
- **Active workspace:** Layout, Modeling, Sculpting, UV Editing, Shading, Animation, Rendering, Compositing, Geometry Nodes, Scripting, or your custom workspaces.
- **Real-time action:**
  - Rendering (`Rendering (Frame X / Y)`).
  - Playing animation (`Playing animation`).
  - Idle state after a few minutes of inactivity (`Idle`).
  - Current mode (Object, Edit, Sculpt, Weight Paint, Texture Paint, Pose, etc.) and last relevant operation (extruding, moving, rotating, sculpting, beveling, etc.).
- **Elapsed session time.**
- **`"Install Me"` button:** links to the installation page (`https://maudevvr.github.io/blender-rich-presence/` by default).

## Compatibility

- **Blender:** `4.2 LTS` through `5.3` (official Extension format with `blender_manifest.toml`).
- **Operating systems:** Windows, macOS, and Linux.
- **Dependencies:** bundles the pure-Python wheel `pypresence-4.6.2-py3-none-any.whl` inside the extension (compatible with Python 3.11 in Blender 4.2–5.0 and Python 3.13 in Blender 5.1–5.3). End users do **not** need `pip`.

---

## Installation

You have three ways to install it from the official extension page: **https://maudevvr.github.io/blender-rich-presence/**

1. **Drag and drop (fastest):** drag the install button from the webpage directly onto your open Blender window and confirm when Blender prompts you.
2. **Remote repository (automatic updates):**
   - In Blender, go to `Edit > Preferences > Get Extensions`.
   - Click the **Repositories** menu (`+`) > **Add Remote Repository**.
   - Paste the URL: `https://maudevvr.github.io/blender-rich-presence/repo/index.json`
   - Search for **Blender Rich Presence** and install it.
3. **Manual download:** download the `.zip` archive from the webpage or [GitHub Releases](https://github.com/MauDevVR/blender-rich-presence/releases) and in Blender go to `Edit > Preferences > Get Extensions > ⌄ > Install from Disk...`.

---

## Discord Developer Portal Setup (optional for forks)

The extension **already comes preconfigured** with its built-in Application ID, so it works immediately after installing and enabling Online Access in Blender.

If you are creating your own fork and want to use a different Discord application or customize assets:

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications) and sign in.
2. Click **New Application**, give it a name (e.g., `Blender`), and accept the terms.
3. Under **General Information**, copy the **Application ID**.
4. Download the official Blender logo from [blender.org/about/logo](https://www.blender.org/about/logo/) (always follow the brand guidelines: use the official logo without altering colors, shape, or proportions).
5. In the Discord portal, go to **Rich Presence > Art Assets** and click **Add Image(s)**:
   - Upload the Blender logo (at least `512x512` px).
   - Set the exact asset name to: **`blender_logo`** (lowercase).
   - Save changes. *(Discord may take a few minutes to propagate the image).*
6. Update `DEFAULT_DISCORD_APP_ID` in `extension/state.py` with your **Application ID** and rebuild the package with `python scripts/build.py`.

In Blender, also make sure **Allow Online Access** is enabled under `Edit > Preferences > System > Network` if you disabled online access globally.

> **Note about the "Install Me" button:** Discord usually hides or disables clicking buttons on your *own* profile when viewing yourself. Ask a friend or check from another account to see the button working normally.

---

## Available Preferences

In `Edit > Preferences > Add-ons > Blender Rich Presence`, you can configure:

- Enable or disable Rich Presence at any time.
- **Private mode:** hides the `.blend` file name.
- Choose which fields to display (project, version, workspace, action/mode, last operation, elapsed time, and `"Install Me"` button).
- Language for Discord status texts and preferences (**Español** / **English**).
- Custom **URL** (`https://...`) for the `"Install Me"` button.

---

## Local Development & Packaging

```powershell
# 1. Create a virtual environment with the same Python version as your Blender (3.13 for Blender 5.1-5.3, 3.11 for 4.2-5.0)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install development dependencies (inside the venv only)
pip install -r requirements-dev.txt

# 3. Run unit tests (no bpy dependency) and linter
pytest -v
ruff check extension scripts tests

# 4. Validate, package (.zip), and generate index.json with Blender
python scripts/build.py
```

Generated artifacts are placed in `dist/repo/` (`blender_rich_presence-<version>.zip` and `index.json`) and `dist/index.html`.

## License

Distributed under the **GPL-3.0-or-later** license. See [LICENSE](../LICENSE) for details.
