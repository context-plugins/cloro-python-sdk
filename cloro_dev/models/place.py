from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detail import Detail, DetailDict


class Place(SdkBaseModel):
    index: int
    """0-based position of the place in this array"""

    title: str
    """Name of the place in its Bing listing. When Bing cites no listing, the heading of the place in the answer."""

    place_id: Optional[str] = Field(default=UNSET, alias="placeId")
    """Bing listing ID. Omitted when Bing cites no listing for the place."""

    link: Optional[str] = UNSET
    """URL of the Bing listing. Omitted when Bing cites no listing for the place."""

    phone: Optional[str] = UNSET
    """Phone number, from the phone link or from a line that holds only a phone number. Omitted when the answer gives
    none."""

    details: list[Detail]
    """Each line of the place that starts with a bold label and a colon, as Bing wrote it, in answer order. The labels
    follow the answer's language, so read the address and hours here. Empty when Bing writes the place with no labeled
    lines."""


class PlaceDict(TypedDict):
    index: int
    title: str
    place_id: NotRequired[str]
    link: NotRequired[str]
    phone: NotRequired[str]
    details: list[DetailDict]
