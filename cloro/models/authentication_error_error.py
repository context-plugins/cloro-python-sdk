from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_authentication_error_error import ErrorAuthenticationErrorError, ErrorAuthenticationErrorErrorDict


class AuthenticationErrorError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorAuthenticationErrorError] = UNSET


class AuthenticationErrorErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorAuthenticationErrorErrorDict]
