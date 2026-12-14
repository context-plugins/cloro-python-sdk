from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_without_details import ErrorWithoutDetails, ErrorWithoutDetailsDict


class AuthenticationErrorErrorCloroDevCountriesApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorWithoutDetails] = UNSET


class AuthenticationErrorErrorCloroDevCountriesApiDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorWithoutDetailsDict]
