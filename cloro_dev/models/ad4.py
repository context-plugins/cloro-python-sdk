from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type6 import Type6OrStr
from .old_price_variant_zdfija import OldPriceVariantZdfija, OldPriceVariantZdfijaDict
from .price_variant_grxbxy import PriceVariantGrxbxy, PriceVariantGrxbxyDict


class Ad4(SdkBaseModel):
    position: float
    """Position of the ad (1-indexed)"""

    title: str
    """Ad title"""

    url: str
    """Ad destination URL"""

    type_: Type6OrStr = Field(alias="type")
    domain: Optional[str] = UNSET
    """Domain name of the advertiser (present when ``type`` is ``TEXT``)"""

    description: Optional[str] = UNSET
    """Ad description text (present when ``type`` is ``TEXT``)"""

    price: Optional[PriceVariantGrxbxy] = UNSET
    old_price: Optional[OldPriceVariantZdfija] = UNSET
    store: Optional[str] = UNSET
    """Retailer name (present when ``type`` is ``SHOPPING``)"""

    image: Optional[str] = UNSET
    """Ad image URL (product photo for shopping ads, hero image for text ads)"""


class Ad4Dict(TypedDict):
    position: float
    title: str
    url: str
    type_: Type6OrStr
    domain: NotRequired[str]
    description: NotRequired[str]
    price: NotRequired[PriceVariantGrxbxyDict]
    old_price: NotRequired[OldPriceVariantZdfijaDict]
    store: NotRequired[str]
    image: NotRequired[str]
