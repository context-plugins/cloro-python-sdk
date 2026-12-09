from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OldPriceAd(SdkBaseModel):
    value: Optional[float] = UNSET
    """The price as a number. Omitted when it does not parse."""

    currency: Optional[str] = UNSET
    """The currency as shown. Omitted when the price shows none."""

    raw: Optional[str] = UNSET
    """The price as shown"""


class OldPriceAdDict(TypedDict):
    value: NotRequired[float]
    currency: NotRequired[str]
    raw: NotRequired[str]
