from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .product1 import Product1, Product1Dict


class ComparisonShoppingSites(SdkBaseModel):
    """Google's comparison shopping sites block, on desktop and mobile. In the EEA, Google shows it on product queries
    (e.g. "fiets kopen") under the EU Digital Markets Act: a list of comparison shopping sites, each with a carousel of
    products. The field is omitted from ``result`` when no such block appears on the SERP, so clients should treat it as
    optional."""

    title: Optional[str] = UNSET
    """Heading of the block as shown (e.g. "Vergelijkingssites", "Comparison sites"), sometimes a category (e.g. "Air
    Fryers"). Absent when Google shows none."""

    products: list[Product1]
    """The products of every site in one list, in page order. The page opens the first site only: the products of the
    other sites, and of the sites behind "More products", have ``expanded: false``. Values are text as Google shows
    them, in the language of the SERP."""


class ComparisonShoppingSitesDict(TypedDict):
    title: NotRequired[str]
    products: list[Product1Dict]
