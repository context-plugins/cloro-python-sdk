from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_chat_gpt_monitor_response import ResultChatGptMonitorResponse, ResultChatGptMonitorResponseDict


class ChatGptMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultChatGptMonitorResponse
    """ChatGPT's response data"""


class ChatGptMonitorResponseDict(TypedDict):
    success: bool
    result: ResultChatGptMonitorResponseDict
