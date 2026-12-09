from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details3 import Details3, Details3Dict


class Error7(SdkBaseModel):
    code: Optional[str] = UNSET
    message: Optional[str] = UNSET
    details: Optional[list[Details3]] = UNSET
    """One entry per invalid field. Sent on request-body validation errors."""

    timestamp: Optional[RFC3339DateTime] = UNSET


class Error7Dict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    details: NotRequired[list[Details3Dict]]
    timestamp: NotRequired[RFC3339DateTime]
