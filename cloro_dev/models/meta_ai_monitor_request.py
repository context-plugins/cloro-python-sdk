from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.country_code7 import CountryCode7OrStr
from .enums.state_parameter import StateParameterOrStr
from .include_meta_ai_monitor_request import IncludeMetaAiMonitorRequest, IncludeMetaAiMonitorRequestDict


class MetaAiMonitorRequest(SdkBaseModel):
    prompt: str
    """The prompt to send to Meta AI, up to 10,000 characters."""

    country: CountryCode7OrStr
    state: Optional[StateParameterOrStr] = UNSET
    include: Optional[IncludeMetaAiMonitorRequest] = UNSET


class MetaAiMonitorRequestDict(TypedDict):
    prompt: str
    country: CountryCode7OrStr
    state: NotRequired[StateParameterOrStr]
    include: NotRequired[IncludeMetaAiMonitorRequestDict]
