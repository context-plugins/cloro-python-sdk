from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .result_ai_mode_monitor_response2 import ResultAiModeMonitorResponse2, ResultAiModeMonitorResponse2Dict


class AiModeMonitorResponse2(SdkBaseModel):
    success: bool
    result: ResultAiModeMonitorResponse2
    """AI Mode response data"""


class AiModeMonitorResponse2Dict(TypedDict):
    success: bool
    result: ResultAiModeMonitorResponse2Dict
