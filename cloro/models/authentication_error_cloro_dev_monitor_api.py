from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_without_details_with_code_as_code_error import (
    ErrorWithoutDetailsWithCodeAsCodeError,
    ErrorWithoutDetailsWithCodeAsCodeErrorDict,
)


class AuthenticationErrorCloroDevMonitorApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorWithoutDetailsWithCodeAsCodeError] = UNSET


class AuthenticationErrorCloroDevMonitorApiDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorWithoutDetailsWithCodeAsCodeErrorDict]
