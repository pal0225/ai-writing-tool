"""ツール画面で共通利用する UI 部品。"""

from __future__ import annotations

from collections.abc import Iterator

import streamlit as st

from core import config
from core.gemini import GeminiError, generate_stream


def tool_header(icon: str, title: str, description: str) -> None:
    """各ツール上部の見出しブロックを描画する。"""
    st.markdown(f"## {icon} {title}")
    st.caption(description)
    st.divider()


def run_generation(
    *,
    system_instruction: str,
    user_prompt: str,
    result_key: str,
) -> None:
    """生成を実行し結果を画面とセッションに反映する共通ハンドラ。

    ``result_key`` ごとに直近の生成結果を保持し、再描画後も表示できるようにする。
    """
    api_key: str | None = st.session_state.get("api_key")
    if not api_key:
        st.error("サイドバーで Gemini API キーを設定してください。")
        return

    model = config.AVAILABLE_MODELS[st.session_state["model_label"]]
    temperature = config.TEMPERATURE_PRESETS[st.session_state["temperature_label"]]

    def _stream() -> Iterator[str]:
        yield from generate_stream(
            api_key=api_key,
            model=model,
            system_instruction=system_instruction,
            user_prompt=user_prompt,
            temperature=temperature,
        )

    st.divider()
    st.markdown("### 生成結果")
    try:
        result = st.write_stream(_stream())
    except GeminiError as exc:
        st.error(str(exc))
        return

    st.session_state[result_key] = result
    _render_copy_area(result, result_key)


def _render_copy_area(text: str, result_key: str) -> None:
    """生成結果をコピーしやすいテキストエリアと文字数を表示する。"""
    if not isinstance(text, str) or not text.strip():
        return
    with st.expander("テキストとしてコピー / 文字数を確認"):
        st.text_area(
            "生成テキスト",
            value=text,
            height=240,
            key=f"copy_{result_key}",
        )
        st.caption(f"文字数: {len(text)} 文字")


def show_cached_result(result_key: str) -> None:
    """セッションに残る直近結果を（あれば）再表示する。"""
    cached = st.session_state.get(result_key)
    if cached:
        st.divider()
        st.markdown("### 直近の生成結果")
        st.markdown(cached)
        _render_copy_area(cached, result_key)
