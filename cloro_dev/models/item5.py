from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Item5(SdkBaseModel):
    """A merchant. Some merchants show a price range, a rating or both in place of the description. Each field that is
    not required is present only when Google shows it."""

    position: float
    """Position in page order (1-indexed)"""

    merchant: str
    """Merchant name as shown"""

    link: str
    """URL of the merchant's page"""

    expanded: bool
    """``true`` if the page shows the merchant without a click"""

    redirect_link: Optional[str] = Field(default=UNSET, alias="redirectLink")
    """Google's ``/goto`` redirect for this link, in the absolute form ``POST /v1/monitor/google/goto`` accepts. Present
    only when Google served the link as a redirect. The sibling link field holds the destination cloro resolved it to,
    or is empty, missing or a ``google.com/goto`` URL when the link is not resolved yet. In that case, resolve this
    value with ``POST /v1/monitor/google/goto``."""

    title: Optional[str] = UNSET
    """Title of the merchant's page"""

    description: Optional[str] = UNSET
    """Text under the title"""

    price_range: Optional[str] = Field(default=UNSET, alias="priceRange")
    """Price range as shown, in the language of the SERP"""

    rating: Optional[float] = UNSET
    """Rating"""

    reviews: Optional[str] = UNSET
    """Number of reviews as shown. Free-form string, not normalized to a number."""


class Item5Dict(TypedDict):
    position: float
    merchant: str
    link: str
    expanded: bool
    redirect_link: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str]
    price_range: NotRequired[str]
    rating: NotRequired[float]
    reviews: NotRequired[str]
