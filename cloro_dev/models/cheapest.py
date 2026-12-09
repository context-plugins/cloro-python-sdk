from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Cheapest(SdkBaseModel):
    """Cheapest fare. On the EU route unit, this value is in each ``supplier``."""

    value: float
    """Numeric fare"""

    currency: str
    """Currency symbol (``£``, ``€``, ``₹``)"""

    raw: str
    """Fare text as shown"""


class CheapestDict(TypedDict):
    value: float
    currency: str
    raw: str
