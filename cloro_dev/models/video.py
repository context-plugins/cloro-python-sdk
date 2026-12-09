from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Video(SdkBaseModel):
    title: str
    """Video title"""

    link: str
    """Watch URL"""

    platform: Optional[str] = UNSET
    """Hosting platform"""

    channel: Optional[str] = UNSET
    """Channel or uploader name"""

    duration: Optional[str] = UNSET
    """Duration label as Gemini shows it"""

    thumbnail: Optional[str] = UNSET
    """Thumbnail URL"""


class VideoDict(TypedDict):
    title: str
    link: str
    platform: NotRequired[str]
    channel: NotRequired[str]
    duration: NotRequired[str]
    thumbnail: NotRequired[str]
