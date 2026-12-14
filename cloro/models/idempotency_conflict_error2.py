from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_idempotency_conflict_error2 import ErrorIdempotencyConflictError2, ErrorIdempotencyConflictError2Dict


class IdempotencyConflictError2(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorIdempotencyConflictError2] = UNSET


class IdempotencyConflictError2Dict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorIdempotencyConflictError2Dict]
