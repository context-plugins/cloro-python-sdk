from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Details4(SdkBaseModel):
    limit: Optional[float] = UNSET


class Details4Dict(TypedDict):
    limit: NotRequired[float]
