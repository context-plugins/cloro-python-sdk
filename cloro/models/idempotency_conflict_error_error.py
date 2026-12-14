from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_idempotency_conflict_error_error import (
    ErrorIdempotencyConflictErrorError,
    ErrorIdempotencyConflictErrorErrorDict,
)


class IdempotencyConflictErrorError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorIdempotencyConflictErrorError] = UNSET


class IdempotencyConflictErrorErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorIdempotencyConflictErrorErrorDict]
