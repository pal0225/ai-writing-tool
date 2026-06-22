# 🖋️ AI ライティングスタジオ

Python + Streamlit + Gemini API でつくる、個人用のオールインワン AI ライティングツールです。
複数のライティング機能を 1 つの画面にまとめています。

## 機能

| ツール | 内容 |
|--------|------|
| 📝 ブログ記事執筆 | テーマ・読者・トーン・文章量を指定して構成付きの記事を生成 |
| ✉️ メール返信作成 | 受信メールと返信方針から、敬語レベルに応じた返信文を作成 |
| 📄 文章要約 | 長文を箇条書き／段落／1行など指定形式で要約 |
| ✍️ 校正・推敲 | 誤字脱字・文法を修正し、文章を読みやすく整える |
| 🔄 リライト・言い換え | トーンや長さを変えて文章を書き換え |
| 📣 SNS・キャッチコピー | X/Instagram/LinkedIn 向け投稿文やコピーを複数案生成 |

## セットアップ

### 1. 依存パッケージのインストール

```powershell
# 仮想環境（任意・推奨）
python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 2. API キーの設定

[Google AI Studio](https://aistudio.google.com/app/apikey) で Gemini API キーを取得します。

`.env.example` をコピーして `.env` を作成し、キーを記入してください。

```powershell
Copy-Item .env.example .env
# .env を編集して GEMINI_API_KEY を設定
```

> `.env` を使わず、アプリのサイドバーから直接キーを入力することもできます。

### 3. 起動

```powershell
streamlit run app.py
```

ブラウザで `http://localhost:8501` が開きます。

## 構成

```
app.py              … エントリポイント（サイドバー・画面振り分け）
core/
  config.py         … モデル・設定値の定数
  gemini.py         … Gemini API ラッパー（ストリーミング生成）
  ui.py             … 共通 UI 部品
tools/
  base.py           … ツール共通のデータ構造
  blog_writer.py    … 各ツール（自己登録方式）
  email_reply.py
  summarizer.py
  proofreader.py
  rewriter.py
  social_post.py
  __init__.py       … ツールレジストリ
```

### ツールの追加方法

1. `tools/` に新しいモジュールを作成し、`render()` 関数と `TOOL = Tool(...)` を定義する
2. `tools/__init__.py` の `ALL_TOOLS` に追加する

これだけでサイドバーに自動で表示されます。

## 備考

- 個人用のためデータベース・ユーザー認証は持ちません。
- API キーはセッション内でのみ利用され、保存されません。
