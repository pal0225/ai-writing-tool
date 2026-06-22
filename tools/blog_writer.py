"""ブログ記事執筆ツール。"""

from __future__ import annotations

import streamlit as st

from core import ui
from tools.base import Tool

_RESULT_KEY = "result_blog"

_SYSTEM = """あなたはプロのブログライター兼編集者です。
読者にとって価値があり、読みやすく、SEO も意識した日本語の記事を書きます。
- 見出し（##, ###）を使い構造化する
- 導入で読者の課題に共感し、結論で要点をまとめる
- 冗長な表現を避け、具体例を交える
出力は Markdown 形式の記事本文のみとし、前置きや解説は書かないでください。"""

_TONES = ["丁寧・親しみやすい", "専門的・信頼感", "カジュアル・口語的", "情熱的・説得的"]
_LENGTHS = {
    "短め（約800字）": "約800字",
    "標準（約1500字）": "約1500字",
    "長め（約3000字）": "約3000字",
}


def _render() -> None:
    ui.tool_header(
        "📝",
        "ブログ記事執筆",
        "テーマと条件を入力すると、構成付きの記事を自動生成します。",
    )

    topic = st.text_input("記事のテーマ・タイトル案 *", placeholder="例: 在宅ワークで集中力を保つ7つの習慣")
    col1, col2 = st.columns(2)
    with col1:
        audience = st.text_input("想定読者", placeholder="例: 在宅勤務を始めた20〜30代")
        tone = st.selectbox("トーン", _TONES)
    with col2:
        keywords = st.text_input("含めたいキーワード（任意・カンマ区切り）", placeholder="集中力, ポモドーロ, 環境作り")
        length_label = st.selectbox("文章量", list(_LENGTHS.keys()), index=1)

    notes = st.text_area("補足・盛り込みたい内容（任意）", placeholder="自分の体験談を交えてほしい など", height=80)

    if st.button("記事を生成", type="primary", use_container_width=True):
        if not topic.strip():
            st.warning("記事のテーマを入力してください。")
            return
        prompt = _build_prompt(topic, audience, tone, keywords, _LENGTHS[length_label], notes)
        ui.run_generation(system_instruction=_SYSTEM, user_prompt=prompt, result_key=_RESULT_KEY)
    else:
        ui.show_cached_result(_RESULT_KEY)


def _build_prompt(
    topic: str, audience: str, tone: str, keywords: str, length: str, notes: str
) -> str:
    lines = [
        f"以下の条件でブログ記事を執筆してください。",
        f"- テーマ/タイトル案: {topic}",
        f"- 想定読者: {audience or '一般読者'}",
        f"- トーン: {tone}",
        f"- 文章量: {length}",
    ]
    if keywords.strip():
        lines.append(f"- 含めるキーワード: {keywords}")
    if notes.strip():
        lines.append(f"- 補足要望: {notes}")
    return "\n".join(lines)


TOOL = Tool(
    key="blog_writer",
    label="ブログ記事執筆",
    icon="📝",
    description="テーマから構成付きの記事を生成",
    render=_render,
)
