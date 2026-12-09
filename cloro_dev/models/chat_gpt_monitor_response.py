from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.result_chat_gpt_monitor_response import ResultChatGptMonitorResponse, ResultChatGptMonitorResponseDict


class ChatGptMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultChatGptMonitorResponse
    """ChatGPT's response data. An array, with one response for each prompt in order, when ``prompt`` is an array."""


class ChatGptMonitorResponseDict(TypedDict):
    success: bool
    result: ResultChatGptMonitorResponseDict
