from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details1 import Details1, Details1Dict


class Error2(SdkBaseModel):
    code: Literal["QUEUE_LIMIT_EXCEEDED"] = "QUEUE_LIMIT_EXCEEDED"
    message: str
    details: Optional[Details1] = UNSET
    timestamp: RFC3339DateTime


class Error2Dict(TypedDict):
    code: Literal["QUEUE_LIMIT_EXCEEDED"]
    message: str
    details: NotRequired[Details1Dict]
    timestamp: RFC3339DateTime
