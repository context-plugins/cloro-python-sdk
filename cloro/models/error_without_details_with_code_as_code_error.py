from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.code_error_cloro_dev_monitor_api import CodeErrorCloroDevMonitorApiOrStr


class ErrorWithoutDetailsWithCodeAsCodeError(SdkBaseModel):
    code: Optional[CodeErrorCloroDevMonitorApiOrStr] = UNSET
    message: Optional[str] = UNSET
    timestamp: Optional[RFC3339DateTime] = UNSET


class ErrorWithoutDetailsWithCodeAsCodeErrorDict(TypedDict):
    code: NotRequired[CodeErrorCloroDevMonitorApiOrStr]
    message: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]
