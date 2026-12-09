from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .price_variant_zxlcoe import PriceVariantZxlcoe, PriceVariantZxlcoeDict
from .ticket import Ticket, TicketDict


class Item3(SdkBaseModel):
    position: float
    """Position within the block (1-indexed)"""

    title: Optional[str] = UNSET
    """Name of the event"""

    kgmid: Optional[str] = UNSET
    """Google Knowledge Graph id of the event. Use it to match an event across queries and devices, or to tell apart two
    events with the same name"""

    date: Optional[str] = UNSET
    """Date label as shown (e.g. "Sat, Nov 14", "Tomorrow", "Nov 19")"""

    date_time: Optional[str] = Field(default=UNSET, alias="dateTime")
    """Date line as shown, with the start time when Google shows one"""

    venue: Optional[str] = UNSET
    """Venue of the event"""

    location: Optional[str] = UNSET
    """City or district of the venue"""

    description: Optional[str] = UNSET
    """Short description shown on the card (e.g. "5K road race")"""

    thumbnail: Optional[str] = UNSET
    """URL of Google's image of the event. Omitted when the page puts the image inline instead of a link to it"""

    price: Optional[PriceVariantZxlcoe] = UNSET
    tickets: Optional[list[Ticket]] = UNSET
    """The row's ticket sellers, in page order, including the ones the user sees when the row is opened. A row with many
    sellers can hold more links than cloro resolves for one page. A ticket whose link is not resolved has an empty
    ``link``: pass its ``redirectLink`` to ``POST /v1/monitor/google/goto`` to get the destination."""


class Item3Dict(TypedDict):
    position: float
    title: NotRequired[str]
    kgmid: NotRequired[str]
    date: NotRequired[str]
    date_time: NotRequired[str]
    venue: NotRequired[str]
    location: NotRequired[str]
    description: NotRequired[str]
    thumbnail: NotRequired[str]
    price: NotRequired[PriceVariantZxlcoeDict]
    tickets: NotRequired[list[TicketDict]]
