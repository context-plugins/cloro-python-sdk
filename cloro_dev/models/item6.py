from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_item6 import LinksItem6, LinksItem6Dict


class Item6(SdkBaseModel):
    """A sight. Each field that is not required is present only when the sight's card shows it."""

    position: float
    """Position in the block (1-indexed)"""

    title: str
    """Name of the sight as shown"""

    place_id: Optional[str] = Field(default=UNSET, alias="placeId")
    """Google entity id of the sight, as on a local pack place"""

    cid: Optional[str] = UNSET
    """Google's numeric place id (CID) as a decimal string. ``https://maps.google.com/?cid=<cid>`` opens the place.
    Tiles only."""

    link: Optional[str] = UNSET
    """The sight's page in Google's viewer: the page that opens when you click the sight on the SERP. Tiles only."""

    rating: Optional[float] = UNSET
    """Rating as shown, out of 5"""

    reviews: Optional[str] = UNSET
    """Review count as shown. Free-form string, not normalized to a number."""

    price: Optional[str] = UNSET
    """Ticket price as shown (e.g. "Free", "From €19.50"), or the price range of a place to eat (e.g. "$1–10")"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Category as shown"""

    hours: Optional[str] = UNSET
    """Opening state as shown (e.g. "Open", "Closed"). Tiles only."""

    links: Optional[LinksItem6] = UNSET
    thumbnail: Optional[str] = UNSET
    """URL of the sight's photo on Google's image server. Omitted when the page embeds the photo instead."""


class Item6Dict(TypedDict):
    position: float
    title: str
    place_id: NotRequired[str]
    cid: NotRequired[str]
    link: NotRequired[str]
    rating: NotRequired[float]
    reviews: NotRequired[str]
    price: NotRequired[str]
    type_: NotRequired[str]
    hours: NotRequired[str]
    links: NotRequired[LinksItem6Dict]
    thumbnail: NotRequired[str]
