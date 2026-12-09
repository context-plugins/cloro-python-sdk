from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error51 import Error51, Error51Dict


class ConcurrentLimitErrorError(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[Error51] = UNSET


class ConcurrentLimitErrorErrorDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[Error51Dict]
