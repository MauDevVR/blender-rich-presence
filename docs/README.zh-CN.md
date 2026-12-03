# Blender Rich Presence

[Español](../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

适用于 **Blender 4.2 LTS – 5.3** 的非官方社区扩展，可在你的 Discord 个人资料中实时显示当前正在处理的项目与 Blender 操作状态，并附带 **Install Me** 按钮方便他人一键跳转安装。

> **商标声明：** 本扩展为社区开发的第三方扩展，**并非** Blender Foundation 官方产品。Blender 名称及标志版权归 [blender.org](https://www.blender.org) 所有。

## 在 Discord 中显示的内容

- **当前项目：** `.blend` 文件名；尚未保存时显示 `"Unsaved project"`（西班牙语模式下为 `"Proyecto sin guardar"`）；开启隐私模式后显示 `"Private project"`。
- **Blender 标志与版本：** 大图（`blender_logo`）及完整版本号（`bpy.app.version_string`）。
- **当前工作区：** Layout、Modeling、Sculpting、UV Editing、Shading、Animation、Rendering、Compositing、Geometry Nodes、Scripting 以及自定义工作区。
- **实时状态：**
  - 正在渲染（`Rendering (Frame X / Y)`）
  - 正在播放动画（`Playing animation`）
  - 长时间无操作时进入空闲状态（`Idle`）
  - 当前模式（Object、Edit、Sculpt、Weight Paint、Texture Paint、Pose 等）及最近一次相关操作（挤出、移动、旋转、雕刻、倒角等）。
- **本次会话已用时间**
- **`"Install Me"` 按钮：** 链接至安装页面（默认为 `https://maudevvr.github.io/blender-rich-presence/`）。

## 兼容性

- **Blender：** `4.2 LTS` 至 `5.3`（采用带 `blender_manifest.toml` 的官方 Extension 格式）。
- **操作系统：** Windows、macOS 与 Linux。
- **依赖项：** 扩展内部已打包纯 Python wheel `pypresence-4.6.2-py3-none-any.whl`（同时兼容 Blender 4.2–5.0 的 Python 3.11 与 Blender 5.1–5.3 的 Python 3.13）。终端用户**无需**使用 `pip`。

---

## 安装方式

可通过官方安装页面 **https://maudevvr.github.io/blender-rich-presence/** 使用以下三种方式安装：

1. **拖拽安装（最快捷）：** 直接将网页上的安装按钮拖入已打开的 Blender 窗口，并在弹窗中确认安装。
2. **远程扩展仓库（支持自动更新）：**
   - 在 Blender 中打开 `Edit > Preferences > Get Extensions`。
   - 点击 **Repositories** 菜单（`+`）> **Add Remote Repository**。
   - 粘贴仓库地址：`https://maudevvr.github.io/blender-rich-presence/repo/index.json`
   - 搜索 **Blender Rich Presence** 并安装。
3. **手动下载安装：** 从网页或 [GitHub Releases](https://github.com/MauDevVR/blender-rich-presence/releases) 下载 `.zip` 安装包，然后在 Blender 中进入 `Edit > Preferences > Get Extensions > ⌄ > Install from Disk...` 选择安装。

---

## 配置 Discord Developer Portal（用于自定义 Fork，可选）

本扩展**已内置预配置好公开 Application ID**，安装并在 Blender 中开启在线访问权限后即可直接使用。

如果你需要基于本项目创建自己的 Fork 并使用自定义的 Discord 应用或图标资源：

1. 打开 [Discord Developer Portal](https://discord.com/developers/applications) 并登录。
2. 点击 **New Application**，填写名称（例如 `Blender`）并同意条款。
3. 在 **General Information** 页面复制 **Application ID**。
4. 从 [blender.org/about/logo](https://www.blender.org/about/logo/) 下载官方 Blender 标志（请遵守品牌规范：不得修改官方标志的颜色、形状或比例）。
5. 在 Discord 门户进入 **Rich Presence > Art Assets**，点击 **Add Image(s)**：
   - 上传 Blender 标志图片（分辨率至少 `512x512` 像素）。
   - 将资源名称严格设为：**`blender_logo`**（全小写）。
   - 保存更改。（*Discord 可能需要几分钟才能同步生效*）。
6. 将 `extension/state.py` 中的 `DEFAULT_DISCORD_APP_ID` 替换为你的 **Application ID**，并运行 `python scripts/build.py` 重新打包。

此外，如果你在 Blender 中全局关闭了联网权限，请在 `Edit > Preferences > System > Network` 中启用 **Allow Online Access**。

> **关于 "Install Me" 按钮的提示：** 当你查看*自己*的 Discord 个人资料时，客户端通常会隐藏或禁用自己资料卡上的按钮点击。可让好友查看或使用另一个账号登录查看，即可确认按钮正常显示与跳转。

---

## 可用偏好设置

在 `Edit > Preferences > Add-ons > Blender Rich Presence` 中可以配置：

- 随时启用或停用 Rich Presence。
- **隐私模式：** 隐藏 `.blend` 文件名。
- 自定义显示字段（项目名、版本号、工作区、当前操作/模式、最近操作、已用时间以及 `"Install Me"` 按钮）。
- Discord 状态与偏好设置界面的语言（**Español** / **English**）。
- `"Install Me"` 按钮的自定义 **URL**（需以 `https://` 开头）。

---

## 本地开发与打包

```powershell
# 1. 使用与目标 Blender 一致的 Python 版本创建虚拟环境（Blender 5.1-5.3 用 3.13，4.2-5.0 用 3.11）
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. 安装开发依赖（仅限虚拟环境内）
pip install -r requirements-dev.txt

# 3. 运行单元测试（不依赖 bpy）与代码检查
pytest -v
ruff check extension scripts tests

# 4. 使用 Blender 校验清单、构建 .zip 并生成 index.json
python scripts/build.py
```

生成的产物位于 `dist/repo/`（`blender_rich_presence-<version>.zip` 和 `index.json`）以及 `dist/index.html`。

## 许可证

基于 **GPL-3.0-or-later** 许可证发布。详情请参阅 [LICENSE](../LICENSE)。
