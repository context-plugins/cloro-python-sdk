from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_google_monitor_response2 import ResultGoogleMonitorResponse2, ResultGoogleMonitorResponse2Dict


class GoogleMonitorResponse2(SdkBaseModel):
    success: bool
    result: ResultGoogleMonitorResponse2
    """Google search results data"""


class GoogleMonitorResponse2Dict(TypedDict):
    success: bool
    result: ResultGoogleMonitorResponse2Dict
