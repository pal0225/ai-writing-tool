"""アプリ全体の設定値と定数を集約するモジュール。"""

from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv()

APP_TITLE = "AI ライティングスタジオ"
APP_ICON = "🖋️"

# 利用可能な Gemini モデル（表示名 -> モデルID）
AVAILABLE_MODELS: dict[str, str] = {
    "Gemini 2.5 Flash（高速・標準）": "gemini-2.5-flash",
    "Gemini 2.5 Pro（高品質・低速）": "gemini-2.5-pro",
    "Gemini 2.0 Flash（軽量）": "gemini-2.0-flash",
}
DEFAULT_MODEL_LABEL = "Gemini 2.5 Flash（高速・標準）"

# 生成の創造性プリセット（ラベル -> temperature）
TEMPERATURE_PRESETS: dict[str, float] = {
    "厳密（事実重視）": 0.2,
    "標準": 0.7,
    "創造的": 1.0,
}
DEFAULT_TEMPERATURE_LABEL = "標準"


def get_api_key_from_env() -> str | None:
    """環境変数から API キーを取得する。未設定なら None。"""
    key = os.getenv("GEMINI_API_KEY")
    if key and key.strip() and key != "your_api_key_here":
        return key.strip()
    return None
