from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .max_price_departure import MaxPriceDeparture, MaxPriceDepartureDict
from .price_with_required_value import PriceWithRequiredValue, PriceWithRequiredValueDict
from .supplier_departure import SupplierDeparture, SupplierDepartureDict


class Departure(SdkBaseModel):
    position: float
    """Position in page order (1-indexed), across the booking sites of the EU route unit"""

    departure_time: str = Field(alias="departureTime")
    """Departure time as shown ("06:29", "5:10 am")"""

    arrival_time: str = Field(alias="arrivalTime")
    """Arrival time as shown"""

    arrival_day_offset: Optional[float] = Field(default=UNSET, alias="arrivalDayOffset")
    """Number of days after the departure day, when the trip arrives on a later day"""

    duration: Optional[str] = UNSET
    """Duration as shown"""

    changes: Optional[str] = UNSET
    """Changes as shown"""

    price: Optional[PriceWithRequiredValue] = UNSET
    max_price: Optional[MaxPriceDeparture] = Field(default=UNSET, alias="maxPrice")
    operator: Optional[str] = UNSET
    """Company or train as shown, or "Multiple trains"
    """

    expanded: bool
    """``true`` if the page shows the departure without a click"""

    supplier: Optional[SupplierDeparture] = UNSET


class DepartureDict(TypedDict):
    position: float
    departure_time: str
    arrival_time: str
    arrival_day_offset: NotRequired[float]
    duration: NotRequired[str]
    changes: NotRequired[str]
    price: NotRequired[PriceWithRequiredValueDict]
    max_price: NotRequired[MaxPriceDepartureDict]
    operator: NotRequired[str]
    expanded: bool
    supplier: NotRequired[SupplierDepartureDict]
