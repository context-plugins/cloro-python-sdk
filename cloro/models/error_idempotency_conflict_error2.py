from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details_error_idempotency_conflict_error2 import (
    DetailsErrorIdempotencyConflictError2,
    DetailsErrorIdempotencyConflictError2Dict,
)
from .enums.code_resourcealreadyexists import CodeResourcealreadyexistsOrStr


class ErrorIdempotencyConflictError2(SdkBaseModel):
    code: Optional[CodeResourcealreadyexistsOrStr] = UNSET
    message: Optional[str] = UNSET
    details: Optional[DetailsErrorIdempotencyConflictError2] = UNSET
    timestamp: Optional[RFC3339DateTime] = UNSET


class ErrorIdempotencyConflictError2Dict(TypedDict):
    code: NotRequired[CodeResourcealreadyexistsOrStr]
    message: NotRequired[str]
    details: NotRequired[DetailsErrorIdempotencyConflictError2Dict]
    timestamp: NotRequired[RFC3339DateTime]
