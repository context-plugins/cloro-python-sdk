from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item1 import Item1, Item1Dict


class VideosVariantAdkpxy(SdkBaseModel):
    items: list[Item1]
    """The cards, in page order"""


class VideosVariantAdkpxyDict(TypedDict):
    items: list[Item1Dict]
