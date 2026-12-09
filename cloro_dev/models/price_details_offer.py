from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PriceDetailsOffer(SdkBaseModel):
    base: Optional[str] = UNSET
    """Base product price"""

    total: Optional[str] = UNSET
    """Total price including any additional costs"""


class PriceDetailsOfferDict(TypedDict):
    base: NotRequired[str]
    total: NotRequired[str]
