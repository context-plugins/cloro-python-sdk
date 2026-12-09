from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Price10(SdkBaseModel):
    """Lowest fare"""

    value: float
    """Numeric fare"""

    currency: str
    """Currency symbol (``£``, ``€``, ``₹``)"""

    raw: str
    """Fare text as shown"""


class Price10Dict(TypedDict):
    value: float
    currency: str
    raw: str
