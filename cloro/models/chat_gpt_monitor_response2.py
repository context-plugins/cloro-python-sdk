from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.result_chat_gpt_monitor_response2 import ResultChatGptMonitorResponse2, ResultChatGptMonitorResponse2Dict


class ChatGptMonitorResponse2(SdkBaseModel):
    success: bool
    result: ResultChatGptMonitorResponse2
    """ChatGPT's response data. An array, with one response for each prompt in order, when ``prompt`` is an array."""


class ChatGptMonitorResponse2Dict(TypedDict):
    success: bool
    result: ResultChatGptMonitorResponse2Dict
