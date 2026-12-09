from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageShowcaseMetadata(SdkBaseModel):
    url: str
    width: Optional[float] = UNSET
    height: Optional[float] = UNSET


class ImageShowcaseMetadataDict(TypedDict):
    url: str
    width: NotRequired[float]
    height: NotRequired[float]
