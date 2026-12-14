from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_details_as_details import ErrorWithDetailsAsDetails, ErrorWithDetailsAsDetailsDict


class NotFoundErrorErrorCloroDevCountriesApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorWithDetailsAsDetails] = UNSET


class NotFoundErrorErrorCloroDevCountriesApiDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorWithDetailsAsDetailsDict]
