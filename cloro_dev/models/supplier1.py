from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cheapest_variant_anbtyq import CheapestVariantAnbtyq, CheapestVariantAnbtyqDict


class Supplier1(SdkBaseModel):
    """EU route unit: the booking site of the departure, with its own summary. The fastest trip and the cheapest fare
    are different on each site."""

    name: str
    """Booking site"""

    expanded: bool
    """``true`` if this booking site is open on the page"""

    domain: Optional[str] = UNSET
    """Domain of the booking site"""

    link: Optional[str] = UNSET
    """The "See more on …" page of the booking site"""

    fastest: Optional[str] = UNSET
    """Duration of the fastest trip on this site as shown"""

    cheapest: Optional[CheapestVariantAnbtyq] = UNSET


class Supplier1Dict(TypedDict):
    name: str
    expanded: bool
    domain: NotRequired[str]
    link: NotRequired[str]
    fastest: NotRequired[str]
    cheapest: NotRequired[CheapestVariantAnbtyqDict]
