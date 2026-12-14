from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product_shopping_card import ProductShoppingCard, ProductShoppingCardDict


class ShoppingCardResultPerplexityMonitorResponse(SdkBaseModel):
    tags: Optional[list[str]] = UNSET
    """Optional category tags for the shopping card"""

    products: Optional[list[ProductShoppingCard]] = UNSET
    """Array of product objects"""


class ShoppingCardResultPerplexityMonitorResponseDict(TypedDict):
    tags: NotRequired[list[str]]
    products: NotRequired[list[ProductShoppingCardDict]]
