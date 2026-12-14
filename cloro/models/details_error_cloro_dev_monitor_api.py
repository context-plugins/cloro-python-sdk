from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetailsErrorCloroDevMonitorApi(SdkBaseModel):
    service: Optional[str] = UNSET


class DetailsErrorCloroDevMonitorApiDict(TypedDict):
    service: NotRequired[str]
