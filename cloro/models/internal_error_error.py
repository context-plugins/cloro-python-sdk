from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_code_as_string import ErrorWithCodeAsString, ErrorWithCodeAsStringDict


class InternalErrorError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorWithCodeAsString] = UNSET


class InternalErrorErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorWithCodeAsStringDict]
