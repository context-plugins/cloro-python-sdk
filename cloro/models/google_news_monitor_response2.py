from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_google_news_monitor_response2 import ResultGoogleNewsMonitorResponse2, ResultGoogleNewsMonitorResponse2Dict


class GoogleNewsMonitorResponse2(SdkBaseModel):
    success: bool
    result: ResultGoogleNewsMonitorResponse2
    """Google News results data"""


class GoogleNewsMonitorResponse2Dict(TypedDict):
    success: bool
    result: ResultGoogleNewsMonitorResponse2Dict
