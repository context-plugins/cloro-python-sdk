from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_google_monitor_response import ResultGoogleMonitorResponse, ResultGoogleMonitorResponseDict


class GoogleMonitorResponse(SdkBaseModel):
    success: bool
    result: ResultGoogleMonitorResponse
    """Google search results data"""


class GoogleMonitorResponseDict(TypedDict):
    success: bool
    result: ResultGoogleMonitorResponseDict
