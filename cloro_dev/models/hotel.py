from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .price_hotel import PriceHotel, PriceHotelDict
from .supplier_hotel import SupplierHotel, SupplierHotelDict


class Hotel(SdkBaseModel):
    position: float
    """Position in the block (1-indexed), across the booking sites of the EU hotel unit"""

    name: str
    """Hotel name"""

    price: Optional[PriceHotel] = UNSET
    rating: Optional[float] = UNSET
    """Rating. Out of 5, or out of ``ratingScale`` when it is present."""

    rating_scale: Optional[float] = Field(default=UNSET, alias="ratingScale")
    """Maximum of the rating, when Google shows it (``10`` for "9/10"). Without it, the rating is out of 5."""

    reviews: Optional[str] = UNSET
    """Review count as shown ("1.7K", "1,2 k")"""

    star_class: Optional[str] = Field(default=UNSET, alias="starClass")
    """Hotel class as shown"""

    deal: Optional[str] = UNSET
    """Deal label as shown ("Great deal", "Great price")"""

    latitude: Optional[float] = UNSET
    """Latitude of the hotel on the map of the pack"""

    longitude: Optional[float] = UNSET
    """Longitude of the hotel on the map of the pack"""

    link: Optional[str] = UNSET
    """Page of the hotel: Google Travel, the booking site, a Google search for the hotel, or the website of the hotel"""

    source: Optional[str] = UNSET
    """EU hotel websites: the website as shown"""

    supplier: Optional[SupplierHotel] = UNSET
    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""


class HotelDict(TypedDict):
    position: float
    name: str
    price: NotRequired[PriceHotelDict]
    rating: NotRequired[float]
    rating_scale: NotRequired[float]
    reviews: NotRequired[str]
    star_class: NotRequired[str]
    deal: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
    link: NotRequired[str]
    source: NotRequired[str]
    supplier: NotRequired[SupplierHotelDict]
    redirect_link: NotRequired[str]
