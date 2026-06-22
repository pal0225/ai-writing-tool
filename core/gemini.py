"""Gemini API との通信を担うラッパーモジュール。

google-genai SDK を薄くラップし、ストリーミング生成を提供する。
UI 層は本モジュール経由でのみ API に触れる（関心の分離）。
"""

from __future__ import annotations

from collections.abc import Iterator

from google import genai
from google.genai import types


class GeminiError(RuntimeError):
    """Gemini API 呼び出しに関する例外。UI 層で握って表示する。"""


def _build_client(api_key: str) -> genai.Client:
    if not api_key:
        raise GeminiError("API キーが設定されていません。")
    try:
        return genai.Client(api_key=api_key)
    except Exception as exc:  # SDK 初期化失敗
        raise GeminiError(f"クライアントの初期化に失敗しました: {exc}") from exc


def generate_stream(
    *,
    api_key: str,
    model: str,
    system_instruction: str,
    user_prompt: str,
    temperature: float,
) -> Iterator[str]:
    """テキストをストリーミング生成し、チャンク文字列を逐次返す。

    Streamlit の ``st.write_stream`` に直接渡せる形にしている。
    """
    client = _build_client(api_key)
    config = types.GenerateContentConfig(
        system_instruction=system_instruction,
        temperature=temperature,
    )
    try:
        stream = client.models.generate_content_stream(
            model=model,
            contents=user_prompt,
            config=config,
        )
        for chunk in stream:
            if chunk.text:
                yield chunk.text
    except Exception as exc:
        raise GeminiError(f"生成中にエラーが発生しました: {exc}") from exc
