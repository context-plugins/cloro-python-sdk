from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .area import Area, AreaDict
from .hotel import Hotel, HotelDict


class HotelResult(SdkBaseModel):
    title: Optional[str] = UNSET
    """Heading of the block, when shown. On mobile, a More hotels carousel has no title."""

    hotels: list[Hotel]
    """The hotels, in page order. Empty in Hotels in popular areas, where the hotels are in ``areas``."""

    areas: Optional[list[Area]] = UNSET
    """Hotels in popular areas (mobile, United States): the areas. Google opens the first area. The hotels of the other
    areas are also returned, with ``expanded: false`` on their area."""


class HotelResultDict(TypedDict):
    title: NotRequired[str]
    hotels: list[HotelDict]
    areas: NotRequired[list[AreaDict]]
