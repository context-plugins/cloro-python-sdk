from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_not_found_error import ErrorNotFoundError, ErrorNotFoundErrorDict


class NotFoundError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorNotFoundError] = UNSET


class NotFoundErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorNotFoundErrorDict]
