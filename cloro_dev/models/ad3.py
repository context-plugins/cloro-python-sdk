from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.block_position1 import BlockPosition1OrStr
from .enums.type5 import Type5OrStr
from .old_price_variant_zdfija import OldPriceVariantZdfija, OldPriceVariantZdfijaDict
from .price_variant_grxbxy import PriceVariantGrxbxy, PriceVariantGrxbxyDict
from .sitelinks1 import Sitelinks1, Sitelinks1Dict


class Ad3(SdkBaseModel):
    position: Optional[float] = UNSET
    """Position within the ad block (1-indexed)"""

    block_position: Optional[BlockPosition1OrStr] = Field(default=UNSET, alias="blockPosition")
    type_: Optional[Type5OrStr] = Field(default=UNSET, alias="type")
    title: Optional[str] = UNSET
    """Ad title"""

    url: Optional[str] = UNSET
    """Destination URL of the ad. For ``type: SHOPPING_CARD`` items this is a Google ``aclk?``-redirected URL."""

    page: Optional[float] = UNSET
    """Page number where the ad was found"""

    displayed_url: Optional[str] = Field(default=UNSET, alias="displayedUrl")
    """Formatted URL as displayed in the ad"""

    domain: Optional[str] = UNSET
    """Domain name of the advertiser"""

    description: Optional[str] = UNSET
    """Ad description text. For ``type: RESULT`` items this is classic ad copy. For ``type: SHOPPING_CARD`` items it
    carries category-specific subtitle fragments joined with ``·`` (e.g. vehicle condition + city: ``Used - 94k miles ·
    Greeley``)."""

    category: Optional[str] = UNSET
    """Carousel header label for shopping-card ads. Examples observed today include ``Sponsored products``, ``Sponsored
    vehicles``, and ``Sponsored hotels``. Omitted for ``type: RESULT`` text ads."""

    price: Optional[PriceVariantGrxbxy] = UNSET
    old_price: Optional[OldPriceVariantZdfija] = Field(default=UNSET, alias="oldPrice")
    store: Optional[str] = UNSET
    """Merchant/dealer name attached to a ``type: SHOPPING_CARD`` ad. For a hotel card inside a text ad, this is the
    advertiser of that text ad (e.g. ``Booking.com``)."""

    rating: Optional[float] = UNSET
    """Average star rating (0–5) on hotel and travel ``type: SHOPPING_CARD`` ads."""

    reviews: Optional[str] = UNSET
    """Review count as displayed by Google (e.g. "3.3k"). Free-form string — not normalized to a number."""

    image_url: Optional[str] = Field(default=UNSET, alias="imageUrl")
    """Hero image URL served by Google's ``encrypted-tbn`` CDN for ``type: SHOPPING_CARD`` ads. Omitted when the
    lazy-image chain cannot resolve a non-placeholder source."""

    sitelinks: Optional[list[Sitelinks1]] = UNSET
    """Sitelinks displayed under the ad"""


class Ad3Dict(TypedDict):
    position: NotRequired[float]
    block_position: NotRequired[BlockPosition1OrStr]
    type_: NotRequired[Type5OrStr]
    title: NotRequired[str]
    url: NotRequired[str]
    page: NotRequired[float]
    displayed_url: NotRequired[str]
    domain: NotRequired[str]
    description: NotRequired[str]
    category: NotRequired[str]
    price: NotRequired[PriceVariantGrxbxyDict]
    old_price: NotRequired[OldPriceVariantZdfijaDict]
    store: NotRequired[str]
    rating: NotRequired[float]
    reviews: NotRequired[str]
    image_url: NotRequired[str]
    sitelinks: NotRequired[list[Sitelinks1Dict]]
