from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item1 import Item1, Item1Dict


class Videos(SdkBaseModel):
    """Cards of Google's Videos carousel, on desktop and mobile. The videos of the AI Overview are in ``aioverview``,
    not here. The field is omitted from ``result`` when the SERP has no Videos carousel."""

    items: list[Item1]
    """The cards, in page order"""


class VideosDict(TypedDict):
    items: list[Item1Dict]
