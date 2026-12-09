from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .price_variant_zxlcoe import PriceVariantZxlcoe, PriceVariantZxlcoeDict
from .price_with_fees_ticket import PriceWithFeesTicket, PriceWithFeesTicketDict


class Ticket(SdkBaseModel):
    source: str
    """Name of the seller (e.g. "Ticketmaster", "Bandsintown")"""

    link: str
    """URL of the seller's page for the event. Empty when cloro did not resolve the link"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""

    icon: Optional[str] = UNSET
    """URL of the seller's logo"""

    price: Optional[PriceVariantZxlcoe] = UNSET
    price_with_fees: Optional[PriceWithFeesTicket] = Field(default=UNSET, alias="priceWithFees")
    official_seller: bool = Field(alias="officialSeller")
    """``true`` when Google marks the seller as the official one, ``false`` otherwise"""


class TicketDict(TypedDict):
    source: str
    link: str
    redirect_link: NotRequired[str]
    icon: NotRequired[str]
    price: NotRequired[PriceVariantZxlcoeDict]
    price_with_fees: NotRequired[PriceWithFeesTicketDict]
    official_seller: bool
