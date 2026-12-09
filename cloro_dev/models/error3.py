from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.code1 import Code1OrStr


class Error3(SdkBaseModel):
    code: Optional[Code1OrStr] = UNSET
    message: Optional[str] = UNSET
    timestamp: Optional[RFC3339DateTime] = UNSET


class Error3Dict(TypedDict):
    code: NotRequired[Code1OrStr]
    message: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]
