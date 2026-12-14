from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_google_monitor_response3 import ResultGoogleMonitorResponse3, ResultGoogleMonitorResponse3Dict


class GoogleMonitorResponse3(SdkBaseModel):
    success: bool
    result: ResultGoogleMonitorResponse3
    """Google search results data"""


class GoogleMonitorResponse3Dict(TypedDict):
    success: bool
    result: ResultGoogleMonitorResponse3Dict
