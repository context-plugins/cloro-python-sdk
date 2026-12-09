from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image2 import Image2, Image2Dict


class InlineImages(SdkBaseModel):
    """Tiles of Google's Images block, on desktop and mobile: the ones the page shows, then the ones behind "Show more
    images", with ``expanded: false``. The field is omitted from ``result`` when the SERP has no Images block."""

    images: Optional[list[Image2]] = UNSET
    """The tiles, in page order"""


class InlineImagesDict(TypedDict):
    images: NotRequired[list[Image2Dict]]
