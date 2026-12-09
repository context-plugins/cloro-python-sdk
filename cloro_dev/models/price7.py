from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Price7(SdkBaseModel):
    """Lowest price of the row's tickets, the one the row shows after "from"
    """

    value: Optional[float] = UNSET
    """Numeric price"""

    currency: Optional[str] = UNSET
    """Currency symbol (e.g. ``$``, ``£``, ``€``, ``R$``)"""

    raw: Optional[str] = UNSET
    """Price text as shown. A free event's price has only ``raw``, the word Google shows (e.g. "Grátis")"""


class Price7Dict(TypedDict):
    value: NotRequired[float]
    currency: NotRequired[str]
    raw: NotRequired[str]
