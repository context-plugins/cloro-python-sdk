from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .price_variant_sfsshp import PriceVariantSfsshp, PriceVariantSfsshpDict


class Ads1(SdkBaseModel):
    title: Optional[str] = UNSET
    """Ad product title"""

    url: Optional[str] = UNSET
    """Ad click-through URL"""

    position: Optional[int] = UNSET
    """Position index of the ad"""

    price: Optional[PriceVariantSfsshp] = UNSET
    store: Optional[str] = UNSET
    """Merchant/store name"""

    rating: Optional[float] = UNSET
    """Product rating"""

    reviews: Optional[str] = UNSET
    """Review count"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""


class Ads1Dict(TypedDict):
    title: NotRequired[str]
    url: NotRequired[str]
    position: NotRequired[int]
    price: NotRequired[PriceVariantSfsshpDict]
    store: NotRequired[str]
    rating: NotRequired[float]
    reviews: NotRequired[str]
    redirect_link: NotRequired[str]
