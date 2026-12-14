from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_grok_monitor_response import ResultGrokMonitorResponse, ResultGrokMonitorResponseDict


class GrokMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultGrokMonitorResponse
    """Grok response data"""


class GrokMonitorResponseDict(TypedDict):
    success: bool
    result: ResultGrokMonitorResponseDict
