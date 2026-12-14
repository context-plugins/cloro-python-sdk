from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_text import TypeTextOrStr
from .old_price_variant_sekwhm import OldPriceVariantSekwhm, OldPriceVariantSekwhmDict
from .price_without_amount import PriceWithoutAmount, PriceWithoutAmountDict


class AdsAioverview(SdkBaseModel):
    position: float
    """Position of the ad (1-indexed)"""

    title: str
    """Ad title"""

    url: str
    """Ad destination URL"""

    type_: TypeTextOrStr = Field(alias="type")
    """Sub-type discriminator. TEXT ads carry ``domain`` + ``description``; SHOPPING ads carry ``price`` + ``store`` (+
    optional ``old_price``). Always present."""

    domain: Optional[str] = UNSET
    """Domain name of the advertiser (present when ``type`` is ``TEXT``)"""

    description: Optional[str] = UNSET
    """Ad description text (present when ``type`` is ``TEXT``)"""

    price: Optional[PriceWithoutAmount] = UNSET
    """Product price (present when ``type`` is ``SHOPPING``). ``currency`` and ``raw`` are always present; ``value`` is
    omitted when the number doesn't parse, and the whole object is omitted when no currency appears beside a number.
    ``raw`` carries the visible text verbatim."""

    old_price: Optional[OldPriceVariantSekwhm] = UNSET
    """Original price before discount (present when ``type`` is ``SHOPPING`` and the ad has sale pricing). Same shape as
    ``price``."""

    store: Optional[str] = UNSET
    """Retailer name (present when ``type`` is ``SHOPPING``)"""

    image: Optional[str] = UNSET
    """Ad image URL (product photo for shopping ads, hero image for text ads)"""


class AdsAioverviewDict(TypedDict):
    position: float
    title: str
    url: str
    type_: TypeTextOrStr
    domain: NotRequired[str]
    description: NotRequired[str]
    price: NotRequired[PriceWithoutAmountDict]
    old_price: NotRequired[OldPriceVariantSekwhmDict]
    store: NotRequired[str]
    image: NotRequired[str]
