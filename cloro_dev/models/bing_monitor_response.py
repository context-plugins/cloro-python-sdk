from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_bing_monitor_response import ResultBingMonitorResponse, ResultBingMonitorResponseDict


class BingMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultBingMonitorResponse


class BingMonitorResponseDict(TypedDict):
    success: bool
    result: ResultBingMonitorResponseDict
