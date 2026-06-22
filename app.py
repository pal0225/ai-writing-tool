"""AI ライティングスタジオ — Streamlit エントリポイント。

サイドバーで API キー・モデル設定とツール選択を行い、
選択されたツールの画面を描画する。
"""

from __future__ import annotations

import streamlit as st

from core import config
from tools import ALL_TOOLS, TOOLS_BY_LABEL

st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon=config.APP_ICON,
    layout="centered",
    initial_sidebar_state="expanded",
)


def _init_session() -> None:
    """セッション状態の初期値を整える。"""
    if "api_key" not in st.session_state:
        st.session_state["api_key"] = config.get_api_key_from_env()
    st.session_state.setdefault("model_label", config.DEFAULT_MODEL_LABEL)
    st.session_state.setdefault("temperature_label", config.DEFAULT_TEMPERATURE_LABEL)


def _render_sidebar() -> str:
    """サイドバーを描画し、選択中ツールのメニューラベルを返す。"""
    with st.sidebar:
        st.markdown(f"# {config.APP_ICON} {config.APP_TITLE}")
        st.caption("Gemini を使った個人用ライティング支援ツール")

        st.divider()
        st.markdown("### 🛠️ ツール")
        labels = list(TOOLS_BY_LABEL.keys())
        selected = st.radio("ツールを選択", labels, label_visibility="collapsed")

        st.divider()
        with st.expander("⚙️ API・生成設定", expanded=st.session_state["api_key"] is None):
            _render_settings()

        st.divider()
        st.caption("APIキーはこの端末のセッション内のみで使用され、保存されません。")
    return selected


def _render_settings() -> None:
    """API キー・モデル・温度の設定 UI。"""
    env_key = config.get_api_key_from_env()
    if env_key:
        st.success("APIキーを環境変数（.env）から読み込みました。")
    else:
        entered = st.text_input(
            "Gemini API キー",
            type="password",
            value=st.session_state.get("api_key") or "",
            placeholder="AI Studio で取得したキーを貼り付け",
            help="https://aistudio.google.com/app/apikey で取得できます。",
        )
        st.session_state["api_key"] = entered.strip() or None

    st.session_state["model_label"] = st.selectbox(
        "モデル",
        list(config.AVAILABLE_MODELS.keys()),
        index=list(config.AVAILABLE_MODELS.keys()).index(st.session_state["model_label"]),
    )
    st.session_state["temperature_label"] = st.select_slider(
        "創造性",
        options=list(config.TEMPERATURE_PRESETS.keys()),
        value=st.session_state["temperature_label"],
    )


def main() -> None:
    _init_session()
    selected_label = _render_sidebar()

    if st.session_state["api_key"] is None:
        st.info("👈 サイドバーの「API・生成設定」から Gemini API キーを設定すると利用できます。")

    tool = TOOLS_BY_LABEL[selected_label]
    tool.render()


if __name__ == "__main__":
    main()
