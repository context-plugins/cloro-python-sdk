from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..ai_mode_monitor_request2 import AiModeMonitorRequest2, AiModeMonitorRequest2Dict
from ..ai_mode_monitor_request2_with_optional_country import (
    AiModeMonitorRequest2WithOptionalCountry,
    AiModeMonitorRequest2WithOptionalCountryDict,
)

AiModeMonitorRequest2AnyOf: TypeAlias = Annotated[
    AiModeMonitorRequest2 | AiModeMonitorRequest2WithOptionalCountry | Unknown, Field(union_mode="left_to_right")
]

AiModeMonitorRequest2AnyOfDict: TypeAlias = AiModeMonitorRequest2Dict | AiModeMonitorRequest2WithOptionalCountryDict
