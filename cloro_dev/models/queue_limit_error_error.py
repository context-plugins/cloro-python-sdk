from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error2 import Error2, Error2Dict


class QueueLimitErrorError(SdkBaseModel):
    success: bool
    error: Error2


class QueueLimitErrorErrorDict(TypedDict):
    success: bool
    error: Error2Dict
