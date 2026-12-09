from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.block_position import BlockPositionOrStr
from .enums.type3 import Type3OrStr
from .old_price_ad2 import OldPriceAd2, OldPriceAd2Dict
from .price_ad2 import PriceAd2, PriceAd2Dict
from .sitelink1 import Sitelink1, Sitelink1Dict


class Ad2(SdkBaseModel):
    position: float
    """Position of the ad among the ads of the same ``blockPosition`` and ``type`` (1-indexed)"""

    block_position: BlockPositionOrStr = Field(alias="blockPosition")
    type_: Type3OrStr = Field(alias="type")
    title: str
    """Ad title. For a shopping card, the full product title"""

    url: str
    """URL that the ad leads to, decoded from Bing's click-tracking URL. It can be a tracking URL of the advertiser"""

    page: float
    """Results page of the ad. Always 1"""

    displayed_url: Optional[str] = Field(default=UNSET, alias="displayedUrl")
    """URL as the text ad displays it"""

    domain: Optional[str] = UNSET
    """Domain of the advertiser, from ``displayedUrl``"""

    description: Optional[str] = UNSET
    """Ad text of a text ad, without the "Sponsored" label"""

    rating: Optional[float] = UNSET
    """Star rating (0–5) that a text ad shows"""

    reviews: Optional[str] = UNSET
    """Review count as the text ad shows it, in the language of the page"""

    sitelinks: Optional[list[Sitelink1]] = UNSET
    """Sitelinks under a text ad"""

    price: Optional[PriceAd2] = UNSET
    old_price: Optional[OldPriceAd2] = Field(default=UNSET, alias="oldPrice")
    store: Optional[str] = UNSET
    """Merchant or dealer on a shopping card"""

    category: Optional[str] = UNSET
    """Label of a side-rail carousel, as Bing shows it. Omitted for text ads and for the shopping carousel"""


class Ad2Dict(TypedDict):
    position: float
    block_position: BlockPositionOrStr
    type_: Type3OrStr
    title: str
    url: str
    page: float
    displayed_url: NotRequired[str]
    domain: NotRequired[str]
    description: NotRequired[str]
    rating: NotRequired[float]
    reviews: NotRequired[str]
    sitelinks: NotRequired[list[Sitelink1Dict]]
    price: NotRequired[PriceAd2Dict]
    old_price: NotRequired[OldPriceAd2Dict]
    store: NotRequired[str]
    category: NotRequired[str]
