# Blender Rich Presence

[Español](../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

**Blender 4.2 LTS – 5.3**용 비공식 커뮤니티 확장 프로그램으로, 현재 작업 중인 프로젝트와 Blender 내 실시간 활동을 Discord 프로필에 표시하며 다른 사용자가 쉽게 설치할 수 있도록 **Install Me** 버튼을 제공합니다.

> **상표권 안내:** 이 확장 프로그램은 커뮤니티에서 개발한 서드파티 확장 기능이며 Blender Foundation의 공식 제품이 **아닙니다**. Blender 명칭과 로고는 [blender.org](https://www.blender.org)의 자산입니다.

## Discord에 표시되는 정보

- **현재 프로젝트:** `.blend` 파일 이름, 저장하지 않은 경우 `"Unsaved project"`(스페인어 설정 시 `"Proyecto sin guardar"`), 비공개 모드 활성화 시 `"Private project"`.
- **Blender 로고 및 버전:** 큰 이미지(`blender_logo`)와 정확한 버전(`bpy.app.version_string`).
- **활성 워크스페이스:** Layout, Modeling, Sculpting, UV Editing, Shading, Animation, Rendering, Compositing, Geometry Nodes, Scripting 또는 사용자 지정 워크스페이스.
- **실시간 작업 상태:**
  - 렌더링 중 (`Rendering (Frame X / Y)`).
  - 애니메이션 재생 중 (`Playing animation`).
  - 일정 시간 활동이 없을 때 대기 상태 (`Idle`).
  - 현재 모드(Object, Edit, Sculpt, Weight Paint, Texture Paint, Pose 등) 및 최근 주요 작업(돌출, 이동, 회전, 스컬프팅, 베벨 등).
- **세션 경과 시간**
- **`"Install Me"` 버튼:** 설치 페이지(기본값: `https://maudevvr.github.io/blender-rich-presence/`)로 연결됩니다.

## 호환성

- **Blender:** `4.2 LTS` ~ `5.3` (`blender_manifest.toml` 기반 공식 Extension 형식).
- **운영체제:** Windows, macOS, Linux.
- **종속성:** 순수 Python wheel인 `pypresence-4.6.2-py3-none-any.whl`이 확장 프로그램 내부에 포함되어 있습니다(Blender 4.2–5.0의 Python 3.11 및 Blender 5.1–5.3의 Python 3.13 모두 지원). 최종 사용자는 `pip`를 사용할 필요가 **없습니다**.

---

## 설치 방법

공식 설치 페이지 **https://maudevvr.github.io/blender-rich-presence/**에서 3가지 방법으로 설치할 수 있습니다.

1. **드래그 앤 드롭(가장 빠름):** 웹페이지의 설치 버튼을 열려 있는 Blender 창으로 직접 드래그한 뒤 확인 창에서 승인하세요.
2. **원격 저장소(자동 업데이트 지원):**
   - Blender에서 `Edit > Preferences > Get Extensions`로 이동합니다.
   - **Repositories** 메뉴(`+`) > **Add Remote Repository**를 클릭합니다.
   - URL `https://maudevvr.github.io/blender-rich-presence/repo/index.json`을 붙여넣습니다.
   - **Blender Rich Presence**를 검색하여 설치합니다.
3. **수동 다운로드:** 웹페이지 또는 [GitHub Releases](https://github.com/MauDevVR/blender-rich-presence/releases)에서 `.zip` 파일을 다운로드한 후, Blender의 `Edit > Preferences > Get Extensions > ⌄ > Install from Disk...`에서 설치합니다.

---

## Discord Developer Portal 설정 (포크용 · 선택 사항)

이 확장 프로그램에는 기본 Application ID가 **미리 설정되어 있어** 설치 후 Blender의 온라인 액세스만 허용하면 즉시 작동합니다.

직접 포크를 만들어 별도의 Discord 앱이나 커스텀 에셋을 사용하려는 경우:

1. [Discord Developer Portal](https://discord.com/developers/applications)에 접속하여 로그인합니다.
2. **New Application**을 클릭하고 이름(예: `Blender`)을 입력한 뒤 약관에 동의합니다.
3. **General Information** 탭에서 **Application ID**를 복사합니다.
4. [blender.org/about/logo](https://www.blender.org/about/logo/)에서 공식 Blender 로고를 다운로드합니다(브랜드 가이드라인을 준수하여 색상, 형태, 비율을 변경하지 않은 공식 로고만 사용하세요).
5. Discord 포털의 **Rich Presence > Art Assets**에서 **Add Image(s)**를 클릭합니다:
   - Blender 로고(최소 `512x512` px)를 업로드합니다.
   - 에셋 이름을 정확히 **`blender_logo`**(소문자)로 입력합니다.
   - 변경 사항을 저장합니다. *(이미지가 반영되기까지 몇 분 정도 걸릴 수 있습니다.)*
6. `extension/state.py`의 `DEFAULT_DISCORD_APP_ID`를 본인의 **Application ID**로 수정하고 `python scripts/build.py`로 패키지를 다시 빌드합니다.

Blender에서 전역 온라인 액세스를 꺼둔 경우 `Edit > Preferences > System > Network`에서 **Allow Online Access**가 활성화되어 있는지 확인하세요.

> **"Install Me" 버튼 참고 사항:** Discord는 *본인* 프로필을 스스로 볼 때 버튼 클릭을 숨기거나 비활성화하는 경우가 많습니다. 친구에게 확인을 부탁하거나 다른 계정에서 확인해 보세요.

---

## 환경 설정 옵션

`Edit > Preferences > Add-ons > Blender Rich Presence`에서 다음을 설정할 수 있습니다:

- 언제든지 Rich Presence 활성화 또는 비활성화.
- **비공개 모드:** `.blend` 파일 이름을 숨깁니다.
- 표시할 항목 선택(프로젝트 이름, 버전, 워크스페이스, 작업/모드, 최근 작업, 경과 시간, `"Install Me"` 버튼).
- Discord 상태 및 설정 UI 언어(**Español** / **English**).
- `"Install Me"` 버튼의 사용자 지정 **URL**(`https://...`).

---

## 로컬 개발 및 패키징

```powershell
# 1. Blender와 동일한 Python 버전으로 가상 환경 생성 (Blender 5.1-5.3은 3.13, 4.2-5.0은 3.11)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. 개발용 종속성 설치 (venv 내부에만 설치)
pip install -r requirements-dev.txt

# 3. 단위 테스트(bpy 불필요) 및 린터 실행
pytest -v
ruff check extension scripts tests

# 4. Blender로 검증, 패키징(.zip) 및 index.json 생성
python scripts/build.py
```

생성된 결과물은 `dist/repo/`(`blender_rich_presence-<version>.zip` 및 `index.json`)와 `dist/index.html`에 저장됩니다.

## 라이선스

**GPL-3.0-or-later** 라이선스로 배포됩니다. 자세한 내용은 [LICENSE](../LICENSE)를 참조하세요.
