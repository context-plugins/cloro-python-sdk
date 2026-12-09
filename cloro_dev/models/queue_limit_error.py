from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error2 import Error2, Error2Dict


class QueueLimitError(SdkBaseModel):
    success: bool
    error: Error2


class QueueLimitErrorDict(TypedDict):
    success: bool
    error: Error2Dict
