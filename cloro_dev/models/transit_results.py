from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cheapest_variant_anbtyq import CheapestVariantAnbtyq, CheapestVariantAnbtyqDict
from .departure import Departure, DepartureDict
from .website import Website, WebsiteDict


class TransitResults(SdkBaseModel):
    """Google's train and bus block (one block for both, and the result does not tell which), shown on route queries
    ("train tickets london to manchester") and on some flight queries ("Consider taking the train"). The key is omitted
    from ``result`` when the SERP has no transit block."""

    title: Optional[str] = UNSET
    """Heading of the block"""

    origin: Optional[str] = UNSET
    """Origin in the route form: a station or a city"""

    destination: Optional[str] = UNSET
    """Destination in the route form"""

    date: Optional[str] = UNSET
    """Date of the departures as shown"""

    fastest: Optional[str] = UNSET
    """Duration of the fastest trip as shown. On the EU route unit, this value is in each ``supplier``."""

    cheapest: Optional[CheapestVariantAnbtyq] = UNSET
    daily_departures: Optional[float] = Field(default=UNSET, alias="dailyDepartures")
    """Number of departures in one day"""

    departures: Optional[list[Departure]] = UNSET
    """All the departures on the page, in page order. This includes the departures that the page shows only after a
    click ("N earlier trains", "More options", a closed booking site), with ``expanded: false``."""

    websites: Optional[list[Website]] = UNSET
    """EU route unit: the transport websites next to the unit, one for each operator"""


class TransitResultsDict(TypedDict):
    title: NotRequired[str]
    origin: NotRequired[str]
    destination: NotRequired[str]
    date: NotRequired[str]
    fastest: NotRequired[str]
    cheapest: NotRequired[CheapestVariantAnbtyqDict]
    daily_departures: NotRequired[float]
    departures: NotRequired[list[DepartureDict]]
    websites: NotRequired[list[WebsiteDict]]
