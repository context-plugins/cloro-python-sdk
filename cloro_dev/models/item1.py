from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_moment import KeyMoment, KeyMomentDict


class Item1(SdkBaseModel):
    position: float
    """Position within the carousel (1-indexed)"""

    title: str
    """Title of the video as shown"""

    link: str
    """URL of the video"""

    platform: Optional[str] = UNSET
    """Site that hosts the video, as shown ("YouTube", or the site's name)"""

    channel: Optional[str] = UNSET
    """Channel or uploader, as shown. Absent when the card shows only the site."""

    date: Optional[str] = UNSET
    """Upload date, as shown"""

    duration: Optional[str] = UNSET
    """Length of the video, as shown"""

    key_moments: Optional[list[KeyMoment]] = Field(default=UNSET, alias="keyMoments")
    """The chapters of the video"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""


class Item1Dict(TypedDict):
    position: float
    title: str
    link: str
    platform: NotRequired[str]
    channel: NotRequired[str]
    date: NotRequired[str]
    duration: NotRequired[str]
    key_moments: NotRequired[list[KeyMomentDict]]
    redirect_link: NotRequired[str]
