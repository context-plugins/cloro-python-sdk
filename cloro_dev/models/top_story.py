from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TopStory(SdkBaseModel):
    position: float
    """Position within the block (1-indexed)"""

    title: str
    """Headline of the article as shown"""

    link: str
    """URL of the article, or the ``google.com/goto`` URL of ``redirectLink`` when the link is not resolved yet"""

    source: str
    """Publisher as shown ("BBC", "Reuters")"""

    date: str
    """Google's relative-time text as shown ("3 hours ago", "1 day ago"). Not normalized to a timestamp."""

    thumbnail: Optional[str] = UNSET
    """URL of the article image. Present only when Google gives the image as a URL: the page inlines some images as
    data, and those are not returned."""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. ``link`` holds the destination cloro resolved it to, or this
    ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this value with ``POST
    /v1/monitor/google/goto``."""


class TopStoryDict(TypedDict):
    position: float
    title: str
    link: str
    source: str
    date: str
    thumbnail: NotRequired[str]
    redirect_link: NotRequired[str]
