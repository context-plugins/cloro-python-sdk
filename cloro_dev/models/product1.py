from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .price_product1 import PriceProduct1, PriceProduct1Dict
from .supplier_product1 import SupplierProduct1, SupplierProduct1Dict


class Product1(SdkBaseModel):
    position: float
    """Position in page order (1-indexed), across the sites"""

    title: str
    """Product name as shown"""

    link: Optional[str] = UNSET
    """The product's page on the comparison site. Omitted for Google Shopping, whose cards open Google's product
    viewer."""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""

    price: Optional[PriceProduct1] = UNSET
    expanded: bool
    """``true`` if the product's site is open on the page"""

    supplier: SupplierProduct1


class Product1Dict(TypedDict):
    position: float
    title: str
    link: NotRequired[str]
    redirect_link: NotRequired[str]
    price: NotRequired[PriceProduct1Dict]
    expanded: bool
    supplier: SupplierProduct1Dict
