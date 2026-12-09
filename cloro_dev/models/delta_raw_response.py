from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .content import Content, ContentDict


class DeltaRawResponse(SdkBaseModel):
    content: Optional[list[Content]] = UNSET


class DeltaRawResponseDict(TypedDict):
    content: NotRequired[list[ContentDict]]
