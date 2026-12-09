from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error1 import Error1, Error1Dict


class InternalErrorError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[Error1] = UNSET


class InternalErrorErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[Error1Dict]
