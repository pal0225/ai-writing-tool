"""SNS投稿・キャッチコピー生成ツール。"""

from __future__ import annotations

import streamlit as st

from core import ui
from tools.base import Tool

_RESULT_KEY = "result_social"

_SYSTEM = """あなたは反応を取るのが得意な SNS マーケター兼コピーライターです。
題材から、思わずクリック・シェアしたくなる投稿文やキャッチコピーを作成します。
- プラットフォームの文化と文字数感覚に合わせる
- 複数案を提示し、それぞれ違う切り口にする
- 必要に応じて絵文字や適切なハッシュタグを添える
出力は案のみとし、各案を見出しで区切ってください。"""

_PLATFORMS = {
    "X（旧Twitter）": "140〜280字程度、簡潔でフック重視。ハッシュタグ2〜3個",
    "Instagram": "やや長め、共感とストーリー性。ハッシュタグ5〜10個",
    "LinkedIn": "ビジネス向け、知見や価値提供を重視。ハッシュタグ3個程度",
    "キャッチコピー": "短い惹句を複数。ハッシュタグ不要",
}


def _render() -> None:
    ui.tool_header(
        "📣",
        "SNS投稿・キャッチコピー",
        "題材を入力すると、投稿文やコピーを複数案つくります。",
    )

    topic = st.text_area("投稿の題材・伝えたいこと *", height=120, placeholder="例: 新発売のオーガニックコーヒーの魅力を広めたい")
    col1, col2 = st.columns(2)
    with col1:
        platform_label = st.selectbox("プラットフォーム", list(_PLATFORMS.keys()))
    with col2:
        count = st.slider("案の数", min_value=2, max_value=6, value=3)

    if st.button("生成する", type="primary", use_container_width=True):
        if not topic.strip():
            st.warning("投稿の題材を入力してください。")
            return
        prompt = (
            f"以下の題材で {platform_label} 向けの投稿案を {count} 案作成してください。\n"
            f"- スタイル: {_PLATFORMS[platform_label]}\n\n"
            f"【題材】\n{topic}"
        )
        ui.run_generation(system_instruction=_SYSTEM, user_prompt=prompt, result_key=_RESULT_KEY)
    else:
        ui.show_cached_result(_RESULT_KEY)


TOOL = Tool(
    key="social_post",
    label="SNS・キャッチコピー",
    icon="📣",
    description="SNS投稿文やキャッチコピーを複数案生成",
    render=_render,
)
