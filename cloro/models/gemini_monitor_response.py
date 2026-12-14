from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_gemini_monitor_response import ResultGeminiMonitorResponse, ResultGeminiMonitorResponseDict


class GeminiMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultGeminiMonitorResponse
    """Gemini response data"""


class GeminiMonitorResponseDict(TypedDict):
    success: bool
    result: ResultGeminiMonitorResponseDict
