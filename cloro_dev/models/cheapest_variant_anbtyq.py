from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CheapestVariantAnbtyq(SdkBaseModel):
    value: float
    """Numeric fare"""

    currency: str
    """Currency symbol (``£``, ``€``, ``₹``)"""

    raw: str
    """Fare text as shown"""


class CheapestVariantAnbtyqDict(TypedDict):
    value: float
    currency: str
    raw: str
