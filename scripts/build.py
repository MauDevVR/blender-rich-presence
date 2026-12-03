"""Build the Blender extension .zip, repository index.json, and install page."""

from __future__ import annotations

import argparse
import glob
import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
EXT_DIR = ROOT_DIR / "extension"
SITE_INDEX = ROOT_DIR / "site" / "index.html"


def find_blender(explicit_path: str | None) -> Path:
    candidates: list[Path] = []
    if explicit_path:
        candidates.append(Path(explicit_path))
    if env_bin := os.environ.get("BLENDER_BIN"):
        candidates.append(Path(env_bin))
    if which_bin := shutil.which("blender"):
        candidates.append(Path(which_bin))

    if sys.platform == "win32":
        candidates.append(Path(r"C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe"))
        for match in sorted(glob.glob(r"C:\Program Files\Blender Foundation\Blender *\blender.exe"), reverse=True):
            candidates.append(Path(match))
    elif sys.platform == "darwin":
        candidates.append(Path("/Applications/Blender.app/Contents/MacOS/Blender"))
    else:
        candidates.extend([Path("/usr/bin/blender"), Path("/usr/local/bin/blender")])

    for candidate in candidates:
        if candidate.is_file():
            return candidate

    raise FileNotFoundError(
        "Blender executable not found. Pass --blender /path/to/blender or set BLENDER_BIN."
    )


def ensure_wheels(manifest: dict[str, object], *, skip_download: bool) -> None:
    wheels = manifest.get("wheels", [])
    if not isinstance(wheels, list):
        return
    for rel_wheel in wheels:
        wheel_path = (EXT_DIR / str(rel_wheel)).resolve()
        if wheel_path.is_file():
            continue
        if skip_download:
            raise FileNotFoundError(f"Missing wheel: {wheel_path}")
        wheel_path.parent.mkdir(parents=True, exist_ok=True)
        # Filename format: <pkg>-<ver>-py3-none-any.whl
        parts = wheel_path.name.split("-")
        if len(parts) < 2:
            raise ValueError(f"Cannot infer package==version from wheel filename: {wheel_path.name}")
        spec = f"{parts[0]}=={parts[1]}"
        subprocess.run(
            [
                sys.executable,
                "-m",
                "pip",
                "download",
                "--only-binary=:all:",
                "--no-deps",
                spec,
                "-d",
                str(wheel_path.parent),
            ],
            check=True,
        )


def run_blender_cmd(blender: Path, *args: str) -> None:
    cmd = [str(blender), "--command", "extension", *args]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT_DIR, check=True)


def render_site_html(output_dir: Path, version: str, zip_name: str, blender_min: str) -> None:
    if not SITE_INDEX.is_file():
        return
    html = SITE_INDEX.read_text(encoding="utf-8")
    html = (
        html.replace("__VERSION__", version)
        .replace("__ZIP_FILENAME__", zip_name)
        .replace("__BLENDER_VERSION_MIN__", blender_min)
    )
    target = output_dir / "index.html"
    target.write_text(html, encoding="utf-8")
    print(f"Generated install page: {target}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Blender Rich Presence extension package.")
    parser.add_argument("--blender", help="Path to Blender executable")
    parser.add_argument("--output-dir", default="dist", help="Output directory (default: dist)")
    parser.add_argument(
        "--skip-wheel-download",
        action="store_true",
        help="Fail instead of downloading missing wheels",
    )
    args = parser.parse_args()

    manifest_path = EXT_DIR / "blender_manifest.toml"
    with manifest_path.open("rb") as fh:
        manifest = tomllib.load(fh)

    ext_id = str(manifest["id"])
    version = str(manifest["version"])
    blender_min = str(manifest["blender_version_min"])
    zip_name = f"{ext_id}-{version}.zip"

    ensure_wheels(manifest, skip_download=args.skip_wheel_download)
    blender = find_blender(args.blender)

    output_dir = (ROOT_DIR / args.output_dir).resolve()
    repo_dir = output_dir / "repo"
    if repo_dir.exists():
        shutil.rmtree(repo_dir)
    repo_dir.mkdir(parents=True, exist_ok=True)

    run_blender_cmd(blender, "validate", str(EXT_DIR))
    run_blender_cmd(blender, "build", "--source-dir", str(EXT_DIR), "--output-dir", str(repo_dir))
    run_blender_cmd(blender, "server-generate", "--repo-dir", str(repo_dir))
    render_site_html(output_dir, version, zip_name, blender_min)

    print(f"Done! Package: {repo_dir / zip_name}")
    print(f"Index:   {repo_dir / 'index.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
