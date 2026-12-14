from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_details_as_details_error import ErrorWithDetailsAsDetailsError, ErrorWithDetailsAsDetailsErrorDict


class ExternalServiceErrorError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorWithDetailsAsDetailsError] = UNSET


class ExternalServiceErrorErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorWithDetailsAsDetailsErrorDict]
