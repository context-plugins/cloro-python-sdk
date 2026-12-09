from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PriceProduct1(SdkBaseModel):
    value: Optional[float] = UNSET
    """Numeric price. Omitted when the number does not parse."""

    currency: str
    """Currency symbol or code (e.g. ``€``, ``Kč``, ``RON``)"""

    raw: str
    """Price as shown. A phone on a monthly plan shows the monthly amount (e.g. "54,99 €/Monat x 24")."""


class PriceProduct1Dict(TypedDict):
    value: NotRequired[float]
    currency: str
    raw: str
