from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BingAimodeAdPrice(SdkBaseModel):
    """A price as shown on the page"""

    value: Optional[float] = UNSET
    """The price as a number. Omitted when it does not parse."""

    currency: Optional[str] = UNSET
    """The currency as shown. Omitted when the price shows none."""

    raw: Optional[str] = UNSET
    """The price as shown"""


class BingAimodeAdPriceDict(TypedDict):
    value: NotRequired[float]
    currency: NotRequired[str]
    raw: NotRequired[str]
