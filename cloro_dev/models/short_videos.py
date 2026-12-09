from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item2 import Item2, Item2Dict


class ShortVideos(SdkBaseModel):
    """Cards of Google's "Short videos" carousel (YouTube Shorts, TikTok, Instagram and Facebook reels), on desktop and
    mobile. Every card the page holds is returned. The field is omitted from ``result`` when the SERP has no Short
    videos carousel."""

    title: Optional[str] = UNSET
    """Heading of the carousel as shown ("Short videos", "Vidéos courtes"), when it has one"""

    expanded: bool
    """``true`` if the carousel is open on the page. ``false`` when it is in a closed section that the user opens with a
    tap."""

    items: list[Item2]
    """The cards, in page order"""


class ShortVideosDict(TypedDict):
    title: NotRequired[str]
    expanded: bool
    items: list[Item2Dict]
