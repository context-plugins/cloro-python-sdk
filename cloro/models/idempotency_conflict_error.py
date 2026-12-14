from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_idempotency_conflict_error import ErrorIdempotencyConflictError, ErrorIdempotencyConflictErrorDict


class IdempotencyConflictError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorIdempotencyConflictError] = UNSET


class IdempotencyConflictErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorIdempotencyConflictErrorDict]
