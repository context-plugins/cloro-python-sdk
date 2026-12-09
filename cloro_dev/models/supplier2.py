from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Supplier2(SdkBaseModel):
    """Booking site that offers the flight, in a route block. It has no ``redirectLink``: Google does not serve this
    ``link`` as a redirect."""

    name: str
    """Name of the booking site"""

    expanded: bool
    """``true`` if the page shows the flights of this site without a click"""

    domain: Optional[str] = UNSET
    """Website of the booking site"""

    link: Optional[str] = UNSET
    """The "See more" link of the site: Google's link to the page of the site for the search (``/travel/clk/g``), or a
    Google Flights page for Google Flights"""


class Supplier2Dict(TypedDict):
    name: str
    expanded: bool
    domain: NotRequired[str]
    link: NotRequired[str]
