"""リライト・言い換えツール。"""

from __future__ import annotations

import streamlit as st

from core import ui
from tools.base import Tool

_RESULT_KEY = "result_rewrite"

_SYSTEM = """あなたは文章のリライトを得意とする編集者です。
入力された文章を、指定された方向性に沿って意味を保ったまま書き換えます。
- 元の情報・主張は変えない
- 指定トーンや長さの要望を最優先する
出力は書き換え後の文章のみとし、解説は書かないでください。"""

_STYLES = {
    "丁寧・フォーマルに": "より丁寧でフォーマルな表現に変換する",
    "カジュアル・口語に": "親しみやすいカジュアルな口語に変換する",
    "簡潔に短く": "意味を保ちつつ無駄を削いで簡潔にする",
    "詳しく膨らませる": "具体例や説明を補い内容を充実させる",
    "別の言い回しに": "同じ意味を保ちつつ表現を一新する（言い換え）",
}


def _render() -> None:
    ui.tool_header(
        "🔄",
        "リライト・言い換え",
        "文章を別のトーンや長さに書き換えます。",
    )

    source = st.text_area("書き換えたい文章 *", height=200, placeholder="ここに文章を貼り付け")
    style_label = st.selectbox("書き換えの方向性", list(_STYLES.keys()))
    extra = st.text_input("追加の要望（任意）", placeholder="例: 専門用語を使わずに など")

    if st.button("書き換える", type="primary", use_container_width=True):
        if not source.strip():
            st.warning("書き換える文章を入力してください。")
            return
        prompt = f"以下の文章を書き換えてください。\n- 方向性: {_STYLES[style_label]}"
        if extra.strip():
            prompt += f"\n- 追加要望: {extra}"
        prompt += f"\n\n【対象の文章】\n{source}"
        ui.run_generation(system_instruction=_SYSTEM, user_prompt=prompt, result_key=_RESULT_KEY)
    else:
        ui.show_cached_result(_RESULT_KEY)


TOOL = Tool(
    key="rewriter",
    label="リライト・言い換え",
    icon="🔄",
    description="トーンや長さを変えて書き換え",
    render=_render,
)
