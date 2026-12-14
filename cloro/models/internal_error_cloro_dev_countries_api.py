from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_without_details_with_code_as_string import (
    ErrorWithoutDetailsWithCodeAsString,
    ErrorWithoutDetailsWithCodeAsStringDict,
)


class InternalErrorCloroDevCountriesApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorWithoutDetailsWithCodeAsString] = UNSET


class InternalErrorCloroDevCountriesApiDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorWithoutDetailsWithCodeAsStringDict]
