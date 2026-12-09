from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .old_price_google_inline_product import OldPriceGoogleInlineProduct, OldPriceGoogleInlineProductDict
from .price_google_inline_product import PriceGoogleInlineProduct, PriceGoogleInlineProductDict


class GoogleInlineProduct(SdkBaseModel):
    title: Optional[str] = UNSET
    """Product title"""

    position: Optional[int] = UNSET
    """1-indexed rank across the ``inlineProducts`` array in DOM/render order."""

    price: Optional[PriceGoogleInlineProduct] = UNSET
    old_price: Optional[OldPriceGoogleInlineProduct] = Field(default=UNSET, alias="oldPrice")
    store: Optional[str] = UNSET
    """Merchant/store name"""

    rating: Optional[float] = UNSET
    """Average rating out of 5, from Google's product data. Absent when Google shows no rating."""

    thumbnail: Optional[str] = UNSET
    """Product image URL"""

    product_link: Optional[str] = Field(default=UNSET, alias="productLink")
    """Direct product URL"""

    product_result_token: Optional[str] = Field(default=UNSET, alias="productResultToken")
    """Token for /api-reference/endpoint/google/product, which returns the product panel that this product opens.
    Expires five minutes after the scrape. Present only when the product links to a Google product panel."""

    product_docid: Optional[str] = Field(default=UNSET, alias="productDocid")
    """Google's ID for the product, read from ``productLink``. The same product has the same value in ``shoppingCards``,
    ``inlineProducts`` and ``productResults`` of one response. Google can change the value between responses, so do not
    use it to identify a product over time. Absent when the link from Google has no ID."""


class GoogleInlineProductDict(TypedDict):
    title: NotRequired[str]
    position: NotRequired[int]
    price: NotRequired[PriceGoogleInlineProductDict]
    old_price: NotRequired[OldPriceGoogleInlineProductDict]
    store: NotRequired[str]
    rating: NotRequired[float]
    thumbnail: NotRequired[str]
    product_link: NotRequired[str]
    product_result_token: NotRequired[str]
    product_docid: NotRequired[str]
