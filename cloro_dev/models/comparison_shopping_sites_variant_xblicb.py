from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product1 import Product1, Product1Dict


class ComparisonShoppingSitesVariantXblicb(SdkBaseModel):
    title: Optional[str] = UNSET
    """Heading of the block as shown (e.g. "Vergelijkingssites", "Comparison sites"), sometimes a category (e.g. "Air
    Fryers"). Absent when Google shows none."""

    products: list[Product1]
    """The products of every site in one list, in page order. The page opens the first site only: the products of the
    other sites, and of the sites behind "More products", have ``expanded: false``. Values are text as Google shows
    them, in the language of the SERP."""


class ComparisonShoppingSitesVariantXblicbDict(TypedDict):
    title: NotRequired[str]
    products: list[Product1Dict]
