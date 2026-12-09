from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rationale import Rationale, RationaleDict
from .reviews import Reviews, ReviewsDict


class ProductDetailsVariantOhrifp(SdkBaseModel):
    rationale: Optional[Rationale] = UNSET
    reviews: Optional[Reviews] = UNSET


class ProductDetailsVariantOhrifpDict(TypedDict):
    rationale: NotRequired[RationaleDict]
    reviews: NotRequired[ReviewsDict]
