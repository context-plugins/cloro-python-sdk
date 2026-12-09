from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .price_option1 import PriceOption1, PriceOption1Dict
from .supplier_option1 import SupplierOption1, SupplierOption1Dict


class Option1(SdkBaseModel):
    position: float
    """Position within the block (1-indexed)"""

    origin: Optional[str] = UNSET
    """City that the flights leave from, in an origins block"""

    destination: Optional[str] = UNSET
    """Destination of the row"""

    airline: Optional[str] = UNSET
    """Airline"""

    supplier: Optional[SupplierOption1] = UNSET
    domain: Optional[str] = UNSET
    """Website of the airline, in an airline websites block"""

    price: Optional[PriceOption1] = UNSET
    price_label: Optional[str] = Field(default=UNSET, alias="priceLabel")
    """Badge on the price"""

    price_note: Optional[str] = Field(default=UNSET, alias="priceNote")
    """Line under the price"""

    duration: Optional[str] = UNSET
    """Flight duration as shown"""

    stops: Optional[str] = UNSET
    """Stops as shown. In an origins block, the number of flights in one day ("5 vuelos directos por día")."""

    stop_count: Optional[float] = Field(default=UNSET, alias="stopCount")
    """Number of stops, in a route block. ``0`` for a direct flight."""

    dates: Optional[str] = UNSET
    """Dates of the trip as shown"""

    link: Optional[str] = UNSET
    """Google Flights page of the row, or Google's link to the airline (``/travel/clk/g``)"""


class Option1Dict(TypedDict):
    position: float
    origin: NotRequired[str]
    destination: NotRequired[str]
    airline: NotRequired[str]
    supplier: NotRequired[SupplierOption1Dict]
    domain: NotRequired[str]
    price: NotRequired[PriceOption1Dict]
    price_label: NotRequired[str]
    price_note: NotRequired[str]
    duration: NotRequired[str]
    stops: NotRequired[str]
    stop_count: NotRequired[float]
    dates: NotRequired[str]
    link: NotRequired[str]
