from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .details_error_cloro_dev_monitor_api import DetailsErrorCloroDevMonitorApi, DetailsErrorCloroDevMonitorApiDict


class ErrorWithDetailsAsDetailsError(SdkBaseModel):
    code: Optional[str] = UNSET
    message: Optional[str] = UNSET
    details: Optional[DetailsErrorCloroDevMonitorApi] = UNSET
    timestamp: Optional[RFC3339DateTime] = UNSET


class ErrorWithDetailsAsDetailsErrorDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    details: NotRequired[DetailsErrorCloroDevMonitorApiDict]
    timestamp: NotRequired[RFC3339DateTime]
