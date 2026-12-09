from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.render_as import RenderAsOrStr
from .product_with_description import ProductWithDescription, ProductWithDescriptionDict


class InlineProduct(SdkBaseModel):
    """Inline product reference that appeared in the response text, or a product card of a gpt-6 answer, including
    pricing and offers"""

    product: Optional[ProductWithDescription] = UNSET
    render_as: Optional[RenderAsOrStr] = UNSET


class InlineProductDict(TypedDict):
    product: NotRequired[ProductWithDescriptionDict]
    render_as: NotRequired[RenderAsOrStr]
