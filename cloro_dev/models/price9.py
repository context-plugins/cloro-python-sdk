from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Price9(SdkBaseModel):
    """Fare, or the low end of a fare range. Omitted when the page shows no fare ("--")."""

    value: float
    """Numeric fare"""

    currency: str
    """Currency symbol (``£``, ``€``, ``₹``)"""

    raw: str
    """Fare text as shown"""


class Price9Dict(TypedDict):
    value: float
    currency: str
    raw: str
