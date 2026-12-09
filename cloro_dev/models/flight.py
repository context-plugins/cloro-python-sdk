from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .option1 import Option1, Option1Dict


class Flight(SdkBaseModel):
    title: Optional[str] = UNSET
    """Heading of the block"""

    expanded: bool
    """``true`` if the block is open on the page. ``false`` when it is a closed section that the user opens with a
    tap."""

    origin: Optional[str] = UNSET
    """Origin of the search as shown"""

    destination: Optional[str] = UNSET
    """Destination of the search as shown. A widget that lists destinations has no ``destination``."""

    dates: Optional[str] = UNSET
    """Dates of the search of an EU block, as shown"""

    departure_date: Optional[str] = Field(default=UNSET, alias="departureDate")
    """Departure date in the form of the widget"""

    return_date: Optional[str] = Field(default=UNSET, alias="returnDate")
    """Return date in the form of the widget. Absent for a one-way search."""

    cabin: Optional[str] = UNSET
    """Cabin class as shown"""

    trip_type: Optional[str] = Field(default=UNSET, alias="tripType")
    """Trip type as shown"""

    passengers: Optional[str] = UNSET
    """Passengers as shown"""

    options: list[Option1]
    """The rows, in page order, also the rows under "More". A row has only the fields that Google shows for it:
    ``airline`` on airline rows, ``destination`` on destination rows, ``origin`` on origins rows, ``supplier`` on route
    block rows."""


class FlightDict(TypedDict):
    title: NotRequired[str]
    expanded: bool
    origin: NotRequired[str]
    destination: NotRequired[str]
    dates: NotRequired[str]
    departure_date: NotRequired[str]
    return_date: NotRequired[str]
    cabin: NotRequired[str]
    trip_type: NotRequired[str]
    passengers: NotRequired[str]
    options: list[Option1Dict]
