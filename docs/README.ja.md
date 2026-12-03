# Blender Rich Presence

[Español](../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

**Blender 4.2 LTS – 5.3** 向けの非公式コミュニティ製拡張機能です。現在作業中のプロジェクトや操作状況をリアルタイムで Discord プロフィールに表示し、他のユーザーが簡単に導入できる **Install Me** ボタンを提供します。

> **商標に関する注意:** 本拡張機能はコミュニティによるサードパーティ製であり、Blender Foundation の公式製品では**ありません**。Blender の名称およびロゴは [blender.org](https://www.blender.org) に帰属します。

## Discord に表示される内容

- **現在のプロジェクト:** `.blend` ファイル名、未保存の場合は `"Unsaved project"`（またはスペイン語設定時は `"Proyecto sin guardar"`）、プライベートモード有効時は `"Private project"` を表示します。
- **Blender のロゴとバージョン:** 大きな画像（`blender_logo`）と正確なバージョン（`bpy.app.version_string`）。
- **アクティブなワークスペース:** Layout、Modeling、Sculpting、UV Editing、Shading、Animation、Rendering、Compositing、Geometry Nodes、Scripting、またはカスタムワークスペース。
- **リアルタイムの操作状況:**
  - レンダリング中（`Rendering (Frame X / Y)`）
  - アニメーション再生中（`Playing animation`）
  - 一定時間操作がない場合の待機状態（`Idle`）
  - 現在のモード（Object、Edit、Sculpt、Weight Paint、Texture Paint、Pose など）および直近の主な操作（押し出し、移動、回転、スカルプト、ベベルなど）。
- **セッションの経過時間**
- **`"Install Me"` ボタン:** インストールページ（デフォルトは `https://maudevvr.github.io/blender-rich-presence/`）へリンクします。

## 対応環境

- **Blender:** `4.2 LTS` ～ `5.3`（`blender_manifest.toml` を使用した公式 Extension 形式）
- **OS:** Windows、macOS、Linux
- **依存関係:** pure-Python wheel である `pypresence-4.6.2-py3-none-any.whl` を拡張機能内に同梱しています（Blender 4.2–5.0 の Python 3.11 および Blender 5.1–5.3 の Python 3.13 に対応）。エンドユーザーが `pip` を実行する必要は**ありません**。

---

## インストール方法

公式インストールページ **https://maudevvr.github.io/blender-rich-presence/** から 3 通りの方法でインストールできます。

1. **ドラッグ＆ドロップ（最速）:** Web ページ上のインストールボタンを開いている Blender のウィンドウへ直接ドラッグし、確認ダイアログで承認します。
2. **リモートリポジトリ（自動更新対応）:**
   - Blender で `Edit > Preferences > Get Extensions` を開きます。
   - **Repositories** メニュー（`+`）> **Add Remote Repository** をクリックします。
   - URL `https://maudevvr.github.io/blender-rich-presence/repo/index.json` を貼り付けます。
   - **Blender Rich Presence** を検索してインストールします。
3. **手動ダウンロード:** Web ページまたは [GitHub Releases](https://github.com/MauDevVR/blender-rich-presence/releases) から `.zip` ファイルをダウンロードし、Blender の `Edit > Preferences > Get Extensions > ⌄ > Install from Disk...` からインストールします。

---

## Discord Developer Portal の設定（フォーク用・任意）

本拡張機能には組み込みの Application ID が**あらかじめ設定されている**ため、インストールして Blender のオンラインアクセスを有効にするだけですぐに動作します。

独自のフォークを作成して別の Discord アプリやカスタムアセットを使用したい場合の手順は以下のとおりです。

1. [Discord Developer Portal](https://discord.com/developers/applications) にアクセスしてログインします。
2. **New Application** をクリックし、名前（例: `Blender`）を入力して規約に同意します。
3. **General Information** タブで **Application ID** をコピーします。
4. [blender.org/about/logo](https://www.blender.org/about/logo/) から Blender 公式ロゴをダウンロードします（ブランドガイドラインに従い、色・形状・比率を変更せず公式ロゴをそのまま使用してください）。
5. Discord ポータルの **Rich Presence > Art Assets** で **Add Image(s)** をクリックします。
   - Blender ロゴ（`512x512` px 以上）をアップロードします。
   - アセット名を正確に **`blender_logo`**（すべて小文字）に設定します。
   - 変更を保存します。（*画像の反映には数分かかる場合があります*）。
6. `extension/state.py` の `DEFAULT_DISCORD_APP_ID` をご自身の **Application ID** に書き換え、`python scripts/build.py` でパッケージを再ビルドします。

Blender 側でグローバルにオンラインアクセスを無効にしている場合は、`Edit > Preferences > System > Network` の **Allow Online Access** を有効にしてください。

> **"Install Me" ボタンに関する注意:** Discord では、自分のプロフィールを自分で閲覧している場合、ボタンが非表示またはクリック不可になる仕様があります。動作確認は友人に見てもらうか、別アカウントから行ってください。

---

## 設定項目

`Edit > Preferences > Add-ons > Blender Rich Presence` で以下を設定できます。

- Rich Presence の有効 / 無効の切り替え
- **プライベートモード:** `.blend` ファイル名を非表示にします
- 表示する項目の選択（プロジェクト名、バージョン、ワークスペース、操作/モード、直近の操作、経過時間、`"Install Me"` ボタン）
- Discord 表示および設定画面の言語（**Español** / **English**）
- `"Install Me"` ボタンのカスタム **URL**（`https://...`）

---

## ローカル開発とパッケージ作成

```powershell
# 1. Blender と同じ Python バージョンで仮想環境を作成（Blender 5.1-5.3 は 3.13、4.2-5.0 は 3.11）
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. 開発用依存関係をインストール（venv 内のみ）
pip install -r requirements-dev.txt

# 3. 単体テスト（bpy 不要）とリンターを実行
pytest -v
ruff check extension scripts tests

# 4. Blender で検証・パッケージ化（.zip）・index.json 生成を実行
python scripts/build.py
```

生成物は `dist/repo/`（`blender_rich_presence-<version>.zip` および `index.json`）と `dist/index.html` に出力されます。

## ライセンス

**GPL-3.0-or-later** ライセンスの下で配布されています。詳細は [LICENSE](../LICENSE) をご覧ください。
