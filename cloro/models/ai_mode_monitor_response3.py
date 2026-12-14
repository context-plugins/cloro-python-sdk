from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_ai_mode_monitor_response3 import ResultAiModeMonitorResponse3, ResultAiModeMonitorResponse3Dict


class AiModeMonitorResponse3(SdkBaseModel):
    success: bool
    result: ResultAiModeMonitorResponse3
    """AI Mode response data"""


class AiModeMonitorResponse3Dict(TypedDict):
    success: bool
    result: ResultAiModeMonitorResponse3Dict
