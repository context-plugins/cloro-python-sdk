from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ads import Ads, AdsDict
from .citation_pill_result_ai_mode_monitor_response import (
    CitationPillResultAiModeMonitorResponse,
    CitationPillResultAiModeMonitorResponseDict,
)
from .google_map_place import GoogleMapPlace, GoogleMapPlaceDict
from .google_place import GooglePlace, GooglePlaceDict
from .inline_product_result import InlineProductResult, InlineProductResultDict
from .product_result import ProductResult, ProductResultDict
from .shopping_card_result_ai_mode_monitor_response import (
    ShoppingCardResultAiModeMonitorResponse,
    ShoppingCardResultAiModeMonitorResponseDict,
)
from .source_result_ai_mode_monitor_response import (
    SourceResultAiModeMonitorResponse,
    SourceResultAiModeMonitorResponseDict,
)
from .video_result import VideoResult, VideoResultDict


class ResultAiModeMonitorResponse(SdkBaseModel):
    """AI Mode response data"""

    text: Optional[str] = UNSET
    """AI Mode's response text"""

    html: Optional[str] = UNSET
    """A URL to the full HTML of the response."""

    sources: Optional[list[SourceResultAiModeMonitorResponse]] = UNSET
    """Array of sources referenced in the response"""

    citation_pills: Optional[list[CitationPillResultAiModeMonitorResponse]] = Field(
        default=UNSET, alias="citationPills"
    )
    """Inline citation pills extracted from the AI Mode answer. Each entry is one (pill, source) pair: when a pill cites
    N sources (Google's ``[Label +N]`` chips), the array contains N entries sharing the same ``citationPillId`` but
    carrying per-source ``label``, ``url``, and ``domain``. Group by ``citationPillId`` to recover the pill-level
    structure. Omitted from ``result`` when the answer carries no pills."""

    markdown: Optional[str] = UNSET
    """AI Mode's response formatted in Markdown (included when include.markdown is true). Converted from Google's live
    page, so element order can shift as Google updates its markup."""

    places: Optional[list[GooglePlace]] = UNSET
    """Inline place cards extracted from the response"""

    shopping_cards: Optional[list[ShoppingCardResultAiModeMonitorResponse]] = Field(
        default=UNSET, alias="shoppingCards"
    )
    """Shopping product information extracted from the response"""

    ads: Optional[Ads] = UNSET
    """Sponsored ad section extracted from the response"""

    inline_products: Optional[list[InlineProductResult]] = Field(default=UNSET, alias="inlineProducts")
    """Inline product cards found within the AI response text"""

    videos: Optional[list[VideoResult]] = UNSET
    """Inline video cards embedded in the AI response (currently YouTube)"""

    map: Optional[list[GoogleMapPlace]] = UNSET
    """GPS-enriched location data extracted from the response"""

    product_results: Optional[list[ProductResult]] = Field(default=UNSET, alias="productResults")
    """Merchant offers per product cluster, up to 6. Returned only when ``include.expandProducts`` is true. See `product
    results </api-reference/endpoint/aimode/product-results>`__."""


class ResultAiModeMonitorResponseDict(TypedDict):
    text: NotRequired[str]
    html: NotRequired[str]
    sources: NotRequired[list[SourceResultAiModeMonitorResponseDict]]
    citation_pills: NotRequired[list[CitationPillResultAiModeMonitorResponseDict]]
    markdown: NotRequired[str]
    places: NotRequired[list[GooglePlaceDict]]
    shopping_cards: NotRequired[list[ShoppingCardResultAiModeMonitorResponseDict]]
    ads: NotRequired[AdsDict]
    inline_products: NotRequired[list[InlineProductResultDict]]
    videos: NotRequired[list[VideoResultDict]]
    map: NotRequired[list[GoogleMapPlaceDict]]
    product_results: NotRequired[list[ProductResultDict]]
