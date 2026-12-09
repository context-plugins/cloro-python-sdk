from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Post(SdkBaseModel):
    position: float
    """Position within the block (1-indexed)"""

    platform: str
    """Platform of the post as shown ("Instagram", "X", "YouTube"). Empty when the card shows no account line."""

    text: str
    """Text of the post as shown. Empty for a post with only an image or a video."""

    link: str
    """URL of the post"""

    date: str
    """Date of the post as shown ("8 hours ago", "Apr 20, 2026"). Empty when the card shows no date."""

    handle: Optional[str] = UNSET
    """Account that posted it, as shown"""

    engagement: Optional[str] = UNSET
    """Count shown before the date ("60+ likes", "3.4K+ views")"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""


class PostDict(TypedDict):
    position: float
    platform: str
    text: str
    link: str
    date: str
    handle: NotRequired[str]
    engagement: NotRequired[str]
    redirect_link: NotRequired[str]
