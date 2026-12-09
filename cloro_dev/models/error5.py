from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.code3 import Code3OrStr


class Error5(SdkBaseModel):
    code: Code3OrStr
    message: str
    """Human-readable error message."""

    details: Optional[dict[str, Any]] = UNSET
    """Additional context about the error, such as field-level validation failures."""

    timestamp: RFC3339DateTime
    """Timestamp when the error occurred."""


class Error5Dict(TypedDict):
    code: Code3OrStr
    message: str
    details: NotRequired[dict[str, Any]]
    timestamp: RFC3339DateTime
