from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_queue_limit_error import ErrorQueueLimitError, ErrorQueueLimitErrorDict


class QueueLimitError(SdkBaseModel):
    success: bool
    error: ErrorQueueLimitError


class QueueLimitErrorDict(TypedDict):
    success: bool
    error: ErrorQueueLimitErrorDict
