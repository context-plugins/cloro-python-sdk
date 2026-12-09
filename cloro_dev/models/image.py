from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Image(SdkBaseModel):
    url: str
    """Image file URL"""

    thumbnail: Optional[str] = UNSET
    """Thumbnail URL"""

    title: Optional[str] = UNSET
    """Title of the page the image comes from. Absent when ``link`` is absent"""

    source: Optional[str] = UNSET
    """Site name, or the photo credit for a licensed stock image"""

    link: Optional[str] = UNSET
    """URL of the page the image comes from. Absent for licensed stock images, which have no page"""

    caption: Optional[str] = UNSET
    """Caption Gemini writes for the image"""


class ImageDict(TypedDict):
    url: str
    thumbnail: NotRequired[str]
    title: NotRequired[str]
    source: NotRequired[str]
    link: NotRequired[str]
    caption: NotRequired[str]
