"""ツールのレジストリ。

各ツールモジュールの ``TOOL`` を集約し、サイドバーから参照できるようにする。
新しいツールを追加する場合は、モジュールを作成しここに登録するだけでよい。
"""

from __future__ import annotations

from tools.base import Tool
from tools.blog_writer import TOOL as _blog
from tools.email_reply import TOOL as _email
from tools.proofreader import TOOL as _proofread
from tools.rewriter import TOOL as _rewrite
from tools.social_post import TOOL as _social
from tools.summarizer import TOOL as _summary

# 表示したい順に並べる
ALL_TOOLS: list[Tool] = [_blog, _email, _summary, _proofread, _rewrite, _social]

TOOLS_BY_LABEL: dict[str, Tool] = {tool.menu_label: tool for tool in ALL_TOOLS}
