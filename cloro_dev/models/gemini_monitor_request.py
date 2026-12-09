from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.country_code1 import CountryCode1OrStr
from .enums.state_parameter import StateParameterOrStr
from .include_gemini_monitor_request import IncludeGeminiMonitorRequest, IncludeGeminiMonitorRequestDict


class GeminiMonitorRequest(SdkBaseModel):
    prompt: str
    """The prompt to send to Gemini"""

    country: CountryCode1OrStr
    include: Optional[IncludeGeminiMonitorRequest] = UNSET
    state: Optional[StateParameterOrStr] = UNSET


class GeminiMonitorRequestDict(TypedDict):
    prompt: str
    country: CountryCode1OrStr
    include: NotRequired[IncludeGeminiMonitorRequestDict]
    state: NotRequired[StateParameterOrStr]
