from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PriceOption1(SdkBaseModel):
    value: Optional[float] = UNSET
    """Numeric price. Omitted when the number does not parse."""

    currency: Optional[str] = UNSET
    """Currency as shown (``$``, ``€``, ``MXN``). Omitted when the text has no currency."""

    raw: str
    """Price text as shown"""


class PriceOption1Dict(TypedDict):
    value: NotRequired[float]
    currency: NotRequired[str]
    raw: str
