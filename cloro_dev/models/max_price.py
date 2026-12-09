from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MaxPrice(SdkBaseModel):
    """High end of a fare range ("₹728 - ₹4,331")"""

    value: float
    """Numeric fare"""

    currency: str
    """Currency symbol (``£``, ``€``, ``₹``)"""

    raw: str
    """Fare text as shown"""


class MaxPriceDict(TypedDict):
    value: float
    currency: str
    raw: str
