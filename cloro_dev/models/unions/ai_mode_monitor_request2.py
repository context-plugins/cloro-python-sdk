from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..ai_mode_monitor_request1 import AiModeMonitorRequest1, AiModeMonitorRequest1Dict
from ..ai_mode_monitor_request3 import AiModeMonitorRequest3, AiModeMonitorRequest3Dict

AiModeMonitorRequest2: TypeAlias = Annotated[
    AiModeMonitorRequest3 | AiModeMonitorRequest1 | Unknown, Field(union_mode="left_to_right")
]

AiModeMonitorRequest2Dict: TypeAlias = AiModeMonitorRequest3Dict | AiModeMonitorRequest1Dict
