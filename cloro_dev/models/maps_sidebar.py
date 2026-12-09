from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .photo import Photo, PhotoDict
from .section import Section, SectionDict


class MapsSidebar(SdkBaseModel):
    id: str
    """Same value as the ``id`` of the place in ``result.map``"""

    name: str
    """Place name"""

    position: int
    """Same value as the ``position`` of the place in ``result.map``"""

    summary: str
    """Intro paragraph of the profile, in Markdown"""

    sections: list[Section]
    """Sections of the profile, in display order. The titles change with the place category."""

    photos: list[Photo]
    """Photos shown in the profile"""

    directions_url: Optional[str] = Field(default=UNSET, alias="directionsUrl")
    """Google Maps directions link"""


class MapsSidebarDict(TypedDict):
    id: str
    name: str
    position: int
    summary: str
    sections: list[SectionDict]
    photos: list[PhotoDict]
    directions_url: NotRequired[str]
