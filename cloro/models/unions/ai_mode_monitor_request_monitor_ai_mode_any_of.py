from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..ai_mode_monitor_request import AiModeMonitorRequest, AiModeMonitorRequestDict
from ..ai_mode_monitor_request_monitor_ai_mode import (
    AiModeMonitorRequestMonitorAiMode,
    AiModeMonitorRequestMonitorAiModeDict,
)

AiModeMonitorRequestMonitorAiModeAnyOf: TypeAlias = Annotated[
    AiModeMonitorRequest | AiModeMonitorRequestMonitorAiMode | Unknown, Field(union_mode="left_to_right")
]

AiModeMonitorRequestMonitorAiModeAnyOfDict: TypeAlias = AiModeMonitorRequestDict | AiModeMonitorRequestMonitorAiModeDict
