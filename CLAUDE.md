# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 概要

Python + Streamlit + Gemini API による個人用オールインワン AI ライティングツール。
データベース・ユーザー認証は意図的に持たない（個人利用のため）。応答は日本語で行う。

## コマンド

```powershell
pip install -r requirements.txt   # 依存インストール
streamlit run app.py              # 起動（http://localhost:8501）
```

- API キーは `.env` の `GEMINI_API_KEY`、またはアプリのサイドバーから入力する（どちらか）。
- テスト/リンタ/ビルドの設定は現状なし。

## アーキテクチャ

レイヤを明確に分離している。**UI 層から Gemini API へ直接触れない**こと。

```
app.py        … エントリ。サイドバーで設定＋ツール選択し、選択ツールの render() を呼ぶだけ
core/         … 横断的な基盤
  config.py   … モデル一覧・温度プリセット・APIキー取得などの定数/設定
  gemini.py   … Gemini API の唯一のラッパー。generate_stream() がストリーミング生成
  ui.py       … 全ツール共通の UI 部品。run_generation() が生成実行の共通ハンドラ
tools/        … 各ライティング機能（1機能=1ファイル）
  base.py     … Tool データクラス（frozen）
  __init__.py … レジストリ。ALL_TOOLS / TOOLS_BY_LABEL を公開
```

### ツールのレジストリ方式（最重要パターン）

各ツールモジュールは末尾で `TOOL = Tool(...)` を定義し自己記述する。
`tools/__init__.py` がそれらを集約して `ALL_TOOLS` リストにする。
`app.py` は `TOOLS_BY_LABEL` から選択ツールを引き、`tool.render()` を呼ぶだけで、
個別ツールを一切 import しない。

**新しいツールを追加する手順:**
1. `tools/<name>.py` を作り、`_render()` 関数と `TOOL = Tool(...)` を定義する
2. `tools/__init__.py` の import と `ALL_TOOLS` に1行追加する

### 各ツール `_render()` の定型

すべてのツールは同じ骨格に従う（既存ファイルを雛形にすること）:
1. `ui.tool_header(icon, title, desc)` で見出し
2. `st.text_area` 等で入力を受け取る
3. 「生成」ボタン押下時: 入力検証 → プロンプト構築 → `ui.run_generation(system_instruction=..., user_prompt=..., result_key=...)`
4. 押下していない分岐（`else`）: `ui.show_cached_result(result_key)` で直近結果を再表示

`result_key` はツールごとに一意な文字列（例 `"result_blog"`）。`st.session_state` 上の結果保持に使う。

### プロンプト設計の規約

- **system_instruction**: 役割・制約・出力フォーマットを定義。「解説や前置きを書かず成果物のみ出力」を明記する。
- **user_prompt**: ユーザー入力を条件リスト＋本文として組み立てる。
- 選択肢（トーン/形式/長さ等）は各ツール内の `dict`（表示ラベル → プロンプト指示文）で定義する。

### 設定の流れ

`app.py` が `st.session_state` に `api_key` / `model_label` / `temperature_label` を保持し、
`core/ui.py` の `run_generation()` がそれらを `config` 経由で実値に解決して `gemini.generate_stream()` に渡す。
ツール側は API キーやモデルを直接意識しない。

## コーディング規約（このリポジトリ固有）

- **Python 3.13** 前提。全モジュール先頭に `from __future__ import annotations` を置き、型ヒントは `str | None` 等の新記法を使う。
- モジュール内専用の関数・定数は `_` プレフィックス（例 `_render`, `_SYSTEM`, `_build_prompt`）。`TOOL` だけが公開シンボル。
- 1ファイル100行前後・最大でも200行を目安に小さく保つ。機能追加は既存ファイル肥大化より新モジュール化を優先。
- 関数化されていない処理を `app.py` に直書きしない（`_render_sidebar` 等のように関数へ）。

## Gemini SDK の注意

- 使用ライブラリは**新 SDK の `google-genai`**（`from google import genai`）。旧 `google-generativeai`（`import google.generativeai`）とは API が異なるため混同しない。
- 利用モデル ID は `core/config.py` の `AVAILABLE_MODELS` に集約: `gemini-2.5-flash` / `gemini-2.5-pro` / `gemini-2.0-flash`。モデル追加はここだけ編集する。
- API 例外はすべて `gemini.GeminiError` に包んで送出し、UI 層（`run_generation`）で握って `st.error` 表示する。`core/gemini.py` 以外で SDK 例外を直接扱わない。

## 環境上の注意（Windows / PowerShell）

- 開発環境は Windows + PowerShell。シェル例は PowerShell 構文で書く（`$env:VAR`、`Copy-Item` 等）。
- **ファイルはすべて UTF-8**。Python 実行時にコンソール（cp932）で日本語が文字化けして見えることがあるが、ファイル内容は正常。文字化けを理由にファイルを書き換えないこと。検証は `py_compile` やインポート確認で行う。
