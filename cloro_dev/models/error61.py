from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details11 import Details11, Details11Dict


class Error61(SdkBaseModel):
    code: Optional[str] = UNSET
    message: Optional[str] = UNSET
    details: Optional[Details11] = UNSET
    timestamp: Optional[RFC3339DateTime] = UNSET


class Error61Dict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    details: NotRequired[Details11Dict]
    timestamp: NotRequired[RFC3339DateTime]
