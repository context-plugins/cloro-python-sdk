from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PriceDetailsOffer(SdkBaseModel):
    """Detailed price breakdown"""

    display_price: Optional[str] = UNSET
    """Formatted display price"""


class PriceDetailsOfferDict(TypedDict):
    display_price: NotRequired[str]
