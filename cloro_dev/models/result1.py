from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ad2 import Ad2, Ad2Dict
from .aioverview_variant_bchiij import AioverviewVariantBchiij, AioverviewVariantBchiijDict
from .organic_result import OrganicResult, OrganicResultDict


class Result1(SdkBaseModel):
    """Bing search results data"""

    organic_results: list[OrganicResult] = Field(alias="organicResults")
    """Organic results of the first results page, in the shape of the Google Search ``organicResults``"""

    ads: Optional[list[Ad2]] = UNSET
    """The ads on the results page, in the shape of the Google Search ``ads``: text ads (``type: RESULT``) and shopping
    cards (``type: SHOPPING_CARD``), in page order. Returned on every request, with no ``include`` flag and no extra
    credits. Omitted when the page has no ads."""

    aioverview: Optional[AioverviewVariantBchiij] = UNSET
    html: Optional[list[str]] = UNSET
    """A URL to the full HTML of the results page that Bing rendered. Only when ``include.html`` is ``true``"""


class Result1Dict(TypedDict):
    organic_results: list[OrganicResultDict]
    ads: NotRequired[list[Ad2Dict]]
    aioverview: NotRequired[AioverviewVariantBchiijDict]
    html: NotRequired[list[str]]
