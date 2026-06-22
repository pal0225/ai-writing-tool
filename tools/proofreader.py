"""校正・推敲ツール。"""

from __future__ import annotations

import streamlit as st

from core import ui
from tools.base import Tool

_RESULT_KEY = "result_proofread"

_SYSTEM = """あなたは熟練の日本語校正者です。
入力された文章の誤字脱字・文法・表現を修正し、より自然で読みやすい文章に推敲します。
- 元の意図とトーンは保つ
- 過剰な書き換えは避ける
出力は次の2部構成にしてください。
## 修正後の文章
（推敲済みの全文）
## 主な修正点
（何をなぜ直したかを箇条書きで簡潔に）"""

_MODES = {
    "誤字脱字・文法のみ": "明らかな誤字脱字と文法ミスのみを最小限修正する",
    "読みやすさも改善": "誤りに加え、冗長表現や言い回しも自然に整える",
    "しっかり推敲": "構成や語彙も含め、文章全体の質を引き上げる",
}


def _render() -> None:
    ui.tool_header(
        "✍️",
        "校正・推敲",
        "文章を貼り付けると、誤りを直し読みやすく整えます。",
    )

    source = st.text_area("校正したい文章 *", height=220, placeholder="ここに文章を貼り付け")
    mode_label = st.radio("校正の強さ", list(_MODES.keys()), horizontal=True)

    if st.button("校正する", type="primary", use_container_width=True):
        if not source.strip():
            st.warning("校正する文章を入力してください。")
            return
        prompt = f"以下の文章を校正・推敲してください。\n- 方針: {_MODES[mode_label]}\n\n【対象の文章】\n{source}"
        ui.run_generation(system_instruction=_SYSTEM, user_prompt=prompt, result_key=_RESULT_KEY)
    else:
        ui.show_cached_result(_RESULT_KEY)


TOOL = Tool(
    key="proofreader",
    label="校正・推敲",
    icon="✍️",
    description="誤字脱字の修正と文章の推敲",
    render=_render,
)
