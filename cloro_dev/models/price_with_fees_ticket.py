from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PriceWithFeesTicket(SdkBaseModel):
    value: Optional[float] = UNSET
    """Numeric price"""

    currency: Optional[str] = UNSET
    """Currency symbol (e.g. ``$``, ``£``, ``€``, ``R$``)"""

    raw: Optional[str] = UNSET
    """Price text as shown. A free event's price has only ``raw``, the word Google shows (e.g. "Grátis")"""


class PriceWithFeesTicketDict(TypedDict):
    value: NotRequired[float]
    currency: NotRequired[str]
    raw: NotRequired[str]
