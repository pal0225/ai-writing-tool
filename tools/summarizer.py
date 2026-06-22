"""文章要約ツール。"""

from __future__ import annotations

import streamlit as st

from core import ui
from tools.base import Tool

_RESULT_KEY = "result_summary"

_SYSTEM = """あなたは要点抽出が得意な編集者です。
入力された文章を、意味を損なわずに分かりやすく要約します。
- 元の文章の重要な論点・結論を漏らさない
- 主観や新情報を加えない
- 指定された形式・長さを守る
出力は要約結果のみとし、解説は書かないでください。"""

_FORMATS = {
    "箇条書き（要点整理）": "重要なポイントを箇条書き（- ）で列挙する",
    "段落（自然な文章）": "自然な文章の段落形式でまとめる",
    "1行（ひとことで）": "最も重要な要点を1〜2文に凝縮する",
}
_LEVELS = {
    "ざっくり（短い）": "全体の約10%の分量",
    "標準": "全体の約25%の分量",
    "詳しめ（長い）": "全体の約40%の分量",
}


def _render() -> None:
    ui.tool_header(
        "📄",
        "文章要約",
        "長文を貼り付けると、指定した形式で要約します。",
    )

    source = st.text_area("要約したい文章 *", height=240, placeholder="ここに記事・議事録・論文などを貼り付け")
    if source.strip():
        st.caption(f"入力文字数: {len(source)} 文字")

    col1, col2 = st.columns(2)
    with col1:
        fmt_label = st.selectbox("出力形式", list(_FORMATS.keys()))
    with col2:
        level_label = st.selectbox("要約の細かさ", list(_LEVELS.keys()), index=1)

    if st.button("要約する", type="primary", use_container_width=True):
        if not source.strip():
            st.warning("要約する文章を入力してください。")
            return
        prompt = _build_prompt(source, _FORMATS[fmt_label], _LEVELS[level_label])
        ui.run_generation(system_instruction=_SYSTEM, user_prompt=prompt, result_key=_RESULT_KEY)
    else:
        ui.show_cached_result(_RESULT_KEY)


def _build_prompt(source: str, fmt: str, level: str) -> str:
    return (
        "以下の文章を要約してください。\n"
        f"- 形式: {fmt}\n"
        f"- 分量の目安: {level}\n\n"
        f"【対象の文章】\n{source}"
    )


TOOL = Tool(
    key="summarizer",
    label="文章要約",
    icon="📄",
    description="長文を指定形式で要約",
    render=_render,
)
