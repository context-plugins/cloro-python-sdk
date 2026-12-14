from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_bing_ai_mode_monitor_response import ResultBingAiModeMonitorResponse, ResultBingAiModeMonitorResponseDict


class BingAiModeMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultBingAiModeMonitorResponse
    """Bing AI Mode response data"""


class BingAiModeMonitorResponseDict(TypedDict):
    success: bool
    result: ResultBingAiModeMonitorResponseDict
