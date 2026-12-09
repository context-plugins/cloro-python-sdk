from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Image2(SdkBaseModel):
    position: float
    """Position within the block (1-indexed)"""

    title: str
    """Title of the image as shown"""

    link: str
    """URL of the page that shows the image, not the image file"""

    source: Optional[str] = UNSET
    """Name of the site as shown"""

    thumbnail: Optional[str] = UNSET
    """URL of Google's thumbnail of the image"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""

    expanded: bool
    """``true`` if the page shows the tile without a click"""


class Image2Dict(TypedDict):
    position: float
    title: str
    link: str
    source: NotRequired[str]
    thumbnail: NotRequired[str]
    redirect_link: NotRequired[str]
    expanded: bool
