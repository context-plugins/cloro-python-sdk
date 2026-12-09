from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Cheapest1(SdkBaseModel):
    """Cheapest fare on this site"""

    value: float
    """Numeric fare"""

    currency: str
    """Currency symbol (``£``, ``€``, ``₹``)"""

    raw: str
    """Fare text as shown"""


class Cheapest1Dict(TypedDict):
    value: float
    currency: str
    raw: str
