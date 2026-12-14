from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product_with_title import ProductWithTitle, ProductWithTitleDict


class ShoppingCardChatGptResult2(SdkBaseModel):
    tags: Optional[list[str]] = UNSET
    """Category tags for the shopping card"""

    products: Optional[list[ProductWithTitle]] = UNSET
    """Array of product information"""


class ShoppingCardChatGptResult2Dict(TypedDict):
    tags: NotRequired[list[str]]
    products: NotRequired[list[ProductWithTitleDict]]
