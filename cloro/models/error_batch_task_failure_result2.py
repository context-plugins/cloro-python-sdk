from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.code_error_batch_task_failure_result2 import CodeErrorBatchTaskFailureResult2OrStr


class ErrorBatchTaskFailureResult2(SdkBaseModel):
    code: CodeErrorBatchTaskFailureResult2OrStr
    """Error code identifying the failure reason."""

    message: str
    """Human-readable error message."""

    details: Optional[dict[str, Any]] = UNSET
    """Additional context about the error, such as field-level validation failures."""

    timestamp: RFC3339DateTime
    """Timestamp when the error occurred."""


class ErrorBatchTaskFailureResult2Dict(TypedDict):
    code: CodeErrorBatchTaskFailureResult2OrStr
    message: str
    details: NotRequired[dict[str, Any]]
    timestamp: RFC3339DateTime
