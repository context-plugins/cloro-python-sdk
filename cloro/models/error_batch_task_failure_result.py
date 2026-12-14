from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.code_error import CodeErrorOrStr


class ErrorBatchTaskFailureResult(SdkBaseModel):
    code: CodeErrorOrStr
    """Error code identifying the failure reason."""

    message: str
    """Human-readable error message."""

    details: Optional[dict[str, Any]] = UNSET
    """Additional context about the error, such as field-level validation failures."""

    timestamp: RFC3339DateTime
    """Timestamp when the error occurred."""


class ErrorBatchTaskFailureResultDict(TypedDict):
    code: CodeErrorOrStr
    message: str
    details: NotRequired[dict[str, Any]]
    timestamp: RFC3339DateTime
