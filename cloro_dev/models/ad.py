from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .old_price_ad import OldPriceAd, OldPriceAdDict
from .price_ad import PriceAd, PriceAdDict
from .sitelink import Sitelink, SitelinkDict


class Ad(SdkBaseModel):
    position: int
    """1-based position of the ad in its block: the product carousel or the text ads"""

    type_: TypeOrStr = Field(alias="type")
    title: str
    """Product name or ad headline"""

    url: str
    """The page that the ad opens, taken from Bing's ad link without opening it. It can be the advertiser's tracking
    link."""

    store: Optional[str] = UNSET
    """Shop or advertiser name"""

    category: Optional[str] = UNSET
    """Header of the product carousel, in the page language. ``SHOPPING_CARD`` only."""

    displayed_url: Optional[str] = Field(default=UNSET, alias="displayedUrl")
    """URL as shown in the text ad. ``RESULT`` only."""

    domain: Optional[str] = UNSET
    """Host of ``url``, without ``www.``. ``RESULT`` only."""

    description: Optional[str] = UNSET
    """Ad text. ``RESULT`` only."""

    image_url: Optional[str] = Field(default=UNSET, alias="imageUrl")
    """Product image, or the image of a text ad that has one"""

    price: Optional[PriceAd] = UNSET
    old_price: Optional[OldPriceAd] = Field(default=UNSET, alias="oldPrice")
    promo_label: Optional[str] = Field(default=UNSET, alias="promoLabel")
    """Badge on the product image"""

    rating: Optional[float] = UNSET
    """Star rating out of 5"""

    reviews: Optional[str] = UNSET
    """Number of reviews as shown"""

    extensions: Optional[list[str]] = UNSET
    """Other lines of the ad as shown, in the page language"""

    sitelinks: Optional[list[Sitelink]] = UNSET
    """Links under the text ad. ``RESULT`` only."""


class AdDict(TypedDict):
    position: int
    type_: TypeOrStr
    title: str
    url: str
    store: NotRequired[str]
    category: NotRequired[str]
    displayed_url: NotRequired[str]
    domain: NotRequired[str]
    description: NotRequired[str]
    image_url: NotRequired[str]
    price: NotRequired[PriceAdDict]
    old_price: NotRequired[OldPriceAdDict]
    promo_label: NotRequired[str]
    rating: NotRequired[float]
    reviews: NotRequired[str]
    extensions: NotRequired[list[str]]
    sitelinks: NotRequired[list[SitelinkDict]]
