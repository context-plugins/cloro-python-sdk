from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product import Product, ProductDict


class ShoppingCard(SdkBaseModel):
    tags: Optional[list[str]] = UNSET
    """Category tags for the shopping card"""

    products: Optional[list[Product]] = UNSET
    """Array of product information"""


class ShoppingCardDict(TypedDict):
    tags: NotRequired[list[str]]
    products: NotRequired[list[ProductDict]]
