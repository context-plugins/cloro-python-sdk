from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details_with_limit import DetailsWithLimit, DetailsWithLimitDict


class ErrorQueueLimitErrorError(SdkBaseModel):
    code: Literal["QUEUE_LIMIT_EXCEEDED"] = "QUEUE_LIMIT_EXCEEDED"
    message: str
    details: Optional[DetailsWithLimit] = UNSET
    timestamp: RFC3339DateTime


class ErrorQueueLimitErrorErrorDict(TypedDict):
    code: Literal["QUEUE_LIMIT_EXCEEDED"]
    message: str
    details: NotRequired[DetailsWithLimitDict]
    timestamp: RFC3339DateTime
