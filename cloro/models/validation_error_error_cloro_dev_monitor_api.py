from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_validation_error_error import ErrorValidationErrorError, ErrorValidationErrorErrorDict


class ValidationErrorErrorCloroDevMonitorApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorValidationErrorError] = UNSET


class ValidationErrorErrorCloroDevMonitorApiDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorValidationErrorErrorDict]
