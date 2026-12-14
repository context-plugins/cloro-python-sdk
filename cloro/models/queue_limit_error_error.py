from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_queue_limit_error_error import ErrorQueueLimitErrorError, ErrorQueueLimitErrorErrorDict


class QueueLimitErrorError(SdkBaseModel):
    success: bool
    error: ErrorQueueLimitErrorError


class QueueLimitErrorErrorDict(TypedDict):
    success: bool
    error: ErrorQueueLimitErrorErrorDict
