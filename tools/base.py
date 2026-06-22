"""ツール共通のデータ構造を定義する。"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Tool:
    """1 つのライティングツールを表す不変データ。

    Attributes:
        key: 内部識別子（一意）。
        label: サイドバーに表示する名称。
        icon: 絵文字アイコン。
        description: ツールの説明文。
        render: 画面描画を行う関数（引数なし）。
    """

    key: str
    label: str
    icon: str
    description: str
    render: Callable[[], None]

    @property
    def menu_label(self) -> str:
        """サイドバーメニュー用の表示文字列。"""
        return f"{self.icon}  {self.label}"
