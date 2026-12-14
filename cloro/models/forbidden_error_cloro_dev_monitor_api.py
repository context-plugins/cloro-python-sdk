from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_without_details_cloro_dev_monitor_api import (
    ErrorWithoutDetailsCloroDevMonitorApi,
    ErrorWithoutDetailsCloroDevMonitorApiDict,
)


class ForbiddenErrorCloroDevMonitorApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    error: Optional[ErrorWithoutDetailsCloroDevMonitorApi] = UNSET


class ForbiddenErrorCloroDevMonitorApiDict(TypedDict):
    success: NotRequired[bool]
    error: NotRequired[ErrorWithoutDetailsCloroDevMonitorApiDict]
