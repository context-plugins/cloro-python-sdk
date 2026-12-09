from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Photo(SdkBaseModel):
    url: str
    """Image URL"""

    source_url: Optional[str] = Field(default=UNSET, alias="sourceUrl")
    """Page the photo comes from"""

    title: Optional[str] = UNSET
    """Title of the source page"""

    caption: Optional[str] = UNSET
    """Description of the photo"""


class PhotoDict(TypedDict):
    url: str
    source_url: NotRequired[str]
    title: NotRequired[str]
    caption: NotRequired[str]
