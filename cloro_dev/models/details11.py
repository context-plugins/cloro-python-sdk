from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Details11(SdkBaseModel):
    service: Optional[str] = UNSET


class Details11Dict(TypedDict):
    service: NotRequired[str]
