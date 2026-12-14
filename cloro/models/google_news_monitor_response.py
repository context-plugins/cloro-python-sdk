from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_google_news_monitor_response import ResultGoogleNewsMonitorResponse, ResultGoogleNewsMonitorResponseDict


class GoogleNewsMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultGoogleNewsMonitorResponse
    """Google News results data"""


class GoogleNewsMonitorResponseDict(TypedDict):
    success: bool
    result: ResultGoogleNewsMonitorResponseDict
