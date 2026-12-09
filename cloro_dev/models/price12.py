from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Price12(SdkBaseModel):
    """Price for the stay shown"""

    value: Optional[float] = UNSET
    """Numeric price. Omitted when the number does not parse."""

    currency: Optional[str] = UNSET
    """Currency symbol (``$``, ``€``, ``kr``). Omitted when the text has no currency."""

    raw: str
    """Price text as shown"""


class Price12Dict(TypedDict):
    value: NotRequired[float]
    currency: NotRequired[str]
    raw: str
