from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SupplierOption1(SdkBaseModel):
    name: str
    """Name of the booking site"""

    expanded: bool
    """``true`` if the page shows the flights of this site without a click"""

    domain: Optional[str] = UNSET
    """Website of the booking site"""

    link: Optional[str] = UNSET
    """The "See more" link of the site: Google's link to the page of the site for the search (``/travel/clk/g``), or a
    Google Flights page for Google Flights"""


class SupplierOption1Dict(TypedDict):
    name: str
    expanded: bool
    domain: NotRequired[str]
    link: NotRequired[str]
