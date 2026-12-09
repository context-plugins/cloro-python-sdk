from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error7 import Error7, Error7Dict


class ValidationErrorError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[Error7] = UNSET


class ValidationErrorErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[Error7Dict]
