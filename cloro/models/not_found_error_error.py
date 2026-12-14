from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_not_found_error_error import ErrorNotFoundErrorError, ErrorNotFoundErrorErrorDict


class NotFoundErrorError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorNotFoundErrorError] = UNSET


class NotFoundErrorErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorNotFoundErrorErrorDict]
