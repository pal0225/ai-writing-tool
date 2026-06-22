"""メール返信文作成ツール。"""

from __future__ import annotations

import streamlit as st

from core import ui
from tools.base import Tool

_RESULT_KEY = "result_email"

_SYSTEM = """あなたは日本のビジネスマナーに精通した秘書です。
受信メールの内容と返信方針をもとに、適切な日本語のメール返信文を作成します。
- 件名は不要、本文のみを書く
- 宛名・挨拶・本文・結びを自然な流れで構成する
- 指定されたトーンと敬語レベルを厳守する
出力は返信メール本文のみとし、解説は書かないでください。"""

_TONES = {
    "フォーマル（社外・初対面）": "最大限に丁寧な敬語",
    "標準ビジネス（取引先・同僚）": "標準的なビジネス敬語",
    "カジュアル（親しい間柄）": "やわらかく親しみやすい丁寧語",
}


def _render() -> None:
    ui.tool_header(
        "✉️",
        "メール返信作成",
        "受け取ったメールと返信したい内容を入力すると、返信文を作成します。",
    )

    received = st.text_area("受信したメール本文 *", height=160, placeholder="お世話になっております。先日の件ですが...")
    intent = st.text_area("返信で伝えたい内容 *", height=100, placeholder="例: 日程を承諾し、来週月曜14時を提案したい")

    col1, col2 = st.columns(2)
    with col1:
        tone_label = st.selectbox("トーン・敬語レベル", list(_TONES.keys()), index=1)
    with col2:
        sender_name = st.text_input("差出人名（任意）", placeholder="例: 山田")

    if st.button("返信文を生成", type="primary", use_container_width=True):
        if not received.strip() or not intent.strip():
            st.warning("受信メールと返信内容の両方を入力してください。")
            return
        prompt = _build_prompt(received, intent, _TONES[tone_label], sender_name)
        ui.run_generation(system_instruction=_SYSTEM, user_prompt=prompt, result_key=_RESULT_KEY)
    else:
        ui.show_cached_result(_RESULT_KEY)


def _build_prompt(received: str, intent: str, tone: str, sender_name: str) -> str:
    lines = [
        "以下のメールに対する返信文を作成してください。",
        f"- 敬語レベル: {tone}",
    ]
    if sender_name.strip():
        lines.append(f"- 差出人（返信者）の名前: {sender_name}")
    lines.append(f"\n【受信したメール】\n{received}")
    lines.append(f"\n【返信で伝えたいこと】\n{intent}")
    return "\n".join(lines)


TOOL = Tool(
    key="email_reply",
    label="メール返信作成",
    icon="✉️",
    description="受信メールへの返信文を作成",
    render=_render,
)
