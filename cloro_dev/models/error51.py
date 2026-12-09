from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details4 import Details4, Details4Dict


class Error51(SdkBaseModel):
    code: Optional[str] = UNSET
    message: Optional[str] = UNSET
    details: Optional[Details4] = UNSET
    timestamp: Optional[RFC3339DateTime] = UNSET


class Error51Dict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    details: NotRequired[Details4Dict]
    timestamp: NotRequired[RFC3339DateTime]
