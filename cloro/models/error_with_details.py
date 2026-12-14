from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details_error import DetailsError, DetailsErrorDict


class ErrorWithDetails(SdkBaseModel):
    code: Optional[str] = UNSET
    message: Optional[str] = UNSET
    details: Optional[list[DetailsError]] = UNSET
    """One entry per invalid field. Sent on request-body validation errors."""

    timestamp: Optional[RFC3339DateTime] = UNSET


class ErrorWithDetailsDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    details: NotRequired[list[DetailsErrorDict]]
    timestamp: NotRequired[RFC3339DateTime]
