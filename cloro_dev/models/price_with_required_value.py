from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PriceWithRequiredValue(SdkBaseModel):
    value: float
    """Numeric fare"""

    currency: str
    """Currency symbol (``£``, ``€``, ``₹``)"""

    raw: str
    """Fare text as shown"""


class PriceWithRequiredValueDict(TypedDict):
    value: float
    currency: str
    raw: str
