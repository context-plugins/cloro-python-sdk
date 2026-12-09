from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image2 import Image2, Image2Dict


class InlineImagesVariantDamros(SdkBaseModel):
    images: Optional[list[Image2]] = UNSET
    """The tiles, in page order"""


class InlineImagesVariantDamrosDict(TypedDict):
    images: NotRequired[list[Image2Dict]]
