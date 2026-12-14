from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details_with_id import DetailsWithId, DetailsWithIdDict


class ErrorWithDetailsAsDetails(SdkBaseModel):
    code: Optional[str] = UNSET
    message: Optional[str] = UNSET
    details: Optional[DetailsWithId] = UNSET
    timestamp: Optional[RFC3339DateTime] = UNSET


class ErrorWithDetailsAsDetailsDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    details: NotRequired[DetailsWithIdDict]
    timestamp: NotRequired[RFC3339DateTime]
