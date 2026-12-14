from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..chat_gpt_result import ChatGptResult, ChatGptResultDict

ResultChatGptMonitorResponse2: TypeAlias = Annotated[
    ChatGptResult | list[ChatGptResult] | Unknown, Field(union_mode="left_to_right")
]
"""ChatGPT's response data. An array, with one response for each prompt in order, when ``prompt`` is an array."""

ResultChatGptMonitorResponse2Dict: TypeAlias = ChatGptResultDict | list[ChatGptResultDict]
