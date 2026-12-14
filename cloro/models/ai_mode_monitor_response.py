from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_ai_mode_monitor_response import ResultAiModeMonitorResponse, ResultAiModeMonitorResponseDict


class AiModeMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultAiModeMonitorResponse
    """AI Mode response data"""


class AiModeMonitorResponseDict(TypedDict):
    success: bool
    result: ResultAiModeMonitorResponseDict
